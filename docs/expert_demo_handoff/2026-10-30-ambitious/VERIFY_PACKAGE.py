"""Verify a saved ZIP or extracted packet without loading models or arrays."""
import argparse
import hashlib
import io
from pathlib import Path, PurePosixPath
import re
import stat
import zipfile

from RUN_REVIEW import NAME, safe_name, strict

FORBIDDEN = {'.pt', '.pth', '.safetensors', '.ckpt', '.bin', '.onnx', '.npz', '.npy',
             '.pkl', '.pickle', '.sqlite', '.sqlite3', '.zip', '.gz', '.pyc', '.pem', '.key'}
TEXT = {'.md', '.json', '.js', '.mjs', '.tsx', '.ts', '.css', '.py', '.toml', '.txt', '.html', '.csv'}
SECRETS = rb'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----|\bsk-proj-[A-Za-z0-9_-]{20,}|\bghp_[A-Za-z0-9]{20,}'


def verify(archive=None, decode_images=False):
    root = Path(__file__).resolve().parent
    z = zipfile.ZipFile(archive) if archive else None
    def read(name):
        if not safe_name(name):
            raise ValueError('Unsafe name')
        if z:
            return z.read(NAME + '/' + name)
        p = root / name
        if p.is_symlink() or not p.resolve().is_relative_to(root):
            raise ValueError('Unsafe member')
        return p.read_bytes()
    try:
        manifest = strict(read('MANIFEST.json'))
        rows = manifest['files']
        names = {r['path'] for r in rows}
        if len(rows) != len(names):
            raise ValueError('Duplicate manifest member')
        if z:
            if z.testzip() is not None or len(z.namelist()) != len(set(z.namelist())) or set(z.namelist()) != {NAME + '/' + n for n in names | {'MANIFEST.json'}}:
                raise ValueError('Archive/member set or CRC mismatch')
            if any(stat.S_ISLNK(i.external_attr >> 16) or i.flag_bits & 1 for i in z.infolist()):
                raise ValueError('Symlink or encrypted member')
        total = jsons = images = 0
        for row in rows:
            name = row['path']
            p = PurePosixPath(name)
            if p.suffix.lower() in FORBIDDEN or any(v in p.parts for v in ('.git', 'node_modules', '.venv', '__pycache__', '.ssh')):
                raise ValueError('Forbidden payload')
            body = read(name)
            if len(body) != row['bytes'] or hashlib.sha256(body).hexdigest() != row['sha256']:
                raise ValueError('Byte/hash mismatch: ' + name)
            total += len(body)
            if p.suffix in TEXT and re.search(SECRETS, body):
                raise ValueError('Secret-shaped payload: ' + name)
            if p.suffix == '.json':
                strict(body)
                jsons += 1
            if decode_images and p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp'):
                from PIL import Image
                with Image.open(io.BytesIO(body)) as image:
                    image.load()
                images += 1
        if total != manifest['payload_bytes'] or total > 100 * 1024**2:
            raise ValueError('Payload total mismatch or cap exceeded')
        mapping = strict(read('preview/MAP.json'))
        if any(r['file'] not in names for r in mapping['api'].values()):
            raise ValueError('Unbound API route')
        return dict(passed=True, payload_files=len(rows), payload_bytes=total,
                    strict_json_files=jsons, decoded_images=images if decode_images else 'not requested')
    finally:
        if z:
            z.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--decode-images', action='store_true', help='Optional existing Pillow check')
    args = parser.parse_args()
    import json
    print(json.dumps(verify(args.archive, args.decode_images), indent=2))
