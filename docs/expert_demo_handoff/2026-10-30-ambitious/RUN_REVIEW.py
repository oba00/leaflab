"""Loopback-only current reference. Standard library; no models or owner files."""
import argparse
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import math
import mimetypes
from pathlib import Path, PurePosixPath
from urllib.parse import parse_qsl, unquote, urlencode, urlsplit
import zipfile

NAME = 'LeafLab_Open_Demo_Expert_Commission_2026-10-30'
MAX_MEMBER = 12 * 1024**2


def strict(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('Duplicate JSON key')
            result[key] = value
        return result
    def refuse(_):
        raise ValueError('Nonfinite JSON')
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=refuse)


def safe_name(name):
    return (isinstance(name, str) and bool(name) and not name.startswith(('/', '.'))
            and '\\' not in name and ':' not in name and
            not any(ord(c) < 32 for c in name) and
            all(part not in ('', '.', '..') for part in name.split('/')))


class Packet:
    def __init__(self, root=None, archive=None):
        self.root = Path(root or Path(__file__).resolve().parent).resolve()
        self.archive = zipfile.ZipFile(archive) if archive else None
        self.manifest = strict(self.raw('MANIFEST.json'))
        self.members = {r['path']: r for r in self.manifest['files']}
        if len(self.members) != len(self.manifest['files']):
            raise ValueError('Duplicate manifest path')
        for name, row in self.members.items():
            if not safe_name(name) or type(row['bytes']) is not int or not 0 <= row['bytes'] <= MAX_MEMBER:
                raise ValueError('Unsafe or oversized member')
        self.mapping = self.json('preview/MAP.json')

    def raw(self, name):
        if not safe_name(name):
            raise ValueError('Unsafe member')
        if self.archive:
            return self.archive.read(NAME + '/' + name)
        target = self.root / name
        if target.is_symlink() or not target.resolve().is_relative_to(self.root):
            raise ValueError('Unsafe local member')
        return target.read_bytes()

    def read(self, name):
        row = self.members[name]
        body = self.raw(name)
        if len(body) != row['bytes'] or hashlib.sha256(body).hexdigest() != row['sha256']:
            raise ValueError('Member integrity failed')
        return body

    def json(self, name):
        return strict(self.read(name))

    def close(self):
        if self.archive:
            self.archive.close()


def teaching(packet, url):
    parsed = urlsplit(url)
    pairs = parse_qsl(parsed.query, keep_blank_values=True)
    args = dict(pairs)
    if len(args) != len(pairs) or not set(args) <= {'contrast', 'outcome', 'seed', 'page'}:
        raise ValueError('Unknown selection')
    contrast, outcome, seed = args.get('contrast', 'b-a'), args.get('outcome', 'correction'), args.get('seed', 'all')
    if contrast not in ('b-a', 'c-a', 'c-b', 'c-d') or outcome not in ('correction', 'regression') or seed not in ('all', '17', '29', '43'):
        raise ValueError('Unknown selection')
    value = packet.json(f'replay/teaching/{contrast}-{outcome}.json')
    rows = [r for r in value['records'] if seed == 'all' or str(r['seed']) == seed]
    pages = max(1, math.ceil(len(rows) / 25))
    page = int(args.get('page', '0'))
    export = parsed.path.endswith('/export')
    if page < 0 or (not export and page >= pages):
        raise ValueError('Page outside selection')
    value.update(total_selected=len(rows), pages=pages, page_size=25,
                 selection=dict(contrast=contrast, outcome=outcome, seed=seed, page=0 if export else page),
                 records=rows if export else rows[page * 25:(page + 1) * 25])
    if not export:
        value.pop('export_scope', None)
    return json.dumps(value, allow_nan=False, ensure_ascii=False).encode()


def resolve(packet, url, method='GET', host='127.0.0.1'):
    def unavailable(status):
        return status, 'application/json', json.dumps(dict(
            error='Portable retained-data reference only. No native execution or owner workspace.',
            ready=False, live_inference=False, review_snapshot=True)).encode()
    if host.split(':')[0] not in ('localhost', '127.0.0.1'):
        return unavailable(403)
    if method not in ('GET', 'HEAD'):
        return unavailable(405)
    try:
        parsed = urlsplit(url)
        path = unquote(parsed.path)
        if parsed.scheme or parsed.netloc or not path.startswith('/') or path.startswith('//') or '\\' in path or '..' in PurePosixPath(path).parts:
            raise ValueError('Unsafe request path')
        if path in ('/api/teaching-cases', '/api/teaching-cases/export'):
            return 200, 'application/json', teaching(packet, url)
        key = path + ('?' + urlencode(sorted(parse_qsl(parsed.query))) if parsed.query else '')
        row = packet.mapping['api'].get(key)
        if row:
            return row['status'], row['content_type'], packet.read(row['file'])
        if path.startswith('/api/'):
            return unavailable(503)
        if path in ('/presenter', '/presenter/'):
            name = 'preview/presenter/index.html'
        elif path.startswith('/presenter/'):
            name = 'preview/presenter/' + path[len('/presenter/'):]
        elif path in ('/full', '/full/'):
            name = 'preview/full-index.html'
        elif path.startswith('/full/'):
            name = 'preview/presenter/' + path[len('/full/'):]
        elif path in ('/contact', '/contact/'):
            name = 'preview/contact/index.html'
        elif path.startswith('/contact/'):
            name = 'preview/contact/' + path[len('/contact/'):]
        else:
            name = path.lstrip('/') or 'START_HERE.html'
        if name not in packet.members:
            return unavailable(404)
        mime = 'text/javascript' if name.endswith(('.mjs', '.js')) else mimetypes.guess_type(name)[0] or 'application/octet-stream'
        return 200, mime, packet.read(name)
    except (KeyError, ValueError, TypeError, OSError, zipfile.BadZipFile):
        return unavailable(400)


def handler(packet):
    class Review(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def serve(self):
            status, mime, body = resolve(packet, self.path, self.command, self.headers.get('Host', ''))
            self.send_response(status)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(body)
        do_GET = serve
        do_HEAD = serve
        do_POST = serve
        do_PUT = serve
        do_DELETE = serve
        do_PATCH = serve
        do_OPTIONS = serve
    return Review


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, help='Read directly from the ZIP without expanding a second tree')
    parser.add_argument('--port', type=int, default=0)
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error('Use a loopback port from 0 to 65535')
    packet = Packet(archive=args.archive)
    server = ThreadingHTTPServer(('127.0.0.1', args.port), handler(packet))
    print(json.dumps(dict(url=f'http://127.0.0.1:{server.server_port}/',
                          demo=f'http://127.0.0.1:{server.server_port}/presenter/',
                          full=f'http://127.0.0.1:{server.server_port}/full/',
                          read_only=True, models_included=False)), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        packet.close()


if __name__ == '__main__':
    main()
