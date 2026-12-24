from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
import zipfile

project = Path.cwd().resolve()
assert project == Path(r'D:\Chatgpt projects\AgriVision-AI')
package = Path(sys.argv[1]).resolve()
assert package.is_relative_to(project / 'dist' / 'windows')
link_pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')

def local_target(document, target):
    if target.startswith(('https:', '#')):
        return None
    return posixpath.normpath(posixpath.join(posixpath.dirname(document), target.split('#', 1)[0]))

if package.is_dir():
    for doc in (package / 'docs').glob('*.md'):
        assert doc.resolve() == doc
        if doc.name == 'RELEASE.md':
            doc.write_text('# AgriSense 0.1.8\n\nLocal unsigned preview. The setup executable and SHA256SUMS.txt are distributed alongside the portable ZIP.\n', encoding='utf8')
            continue
        relative = doc.relative_to(package).as_posix()
        def rewrite(match):
            dest = local_target(relative, match[2])
            return match[0] if dest is None or (package / dest).is_file() else match[1] + ' (source workspace)'
        doc.write_text(link_pattern.sub(rewrite, doc.read_text(encoding='utf-8-sig')), encoding='utf8')
else:
    with zipfile.ZipFile(package) as archive:
        names = set(archive.namelist())
        for image in (project / 'docs' / 'images').glob('*.png'):
            assert archive.read('docs/images/' + image.name) == image.read_bytes(), image.name
        for name in names:
            if name.startswith('docs/') and name.endswith('.md'):
                for _, target in link_pattern.findall(archive.read(name).decode('utf-8-sig')):
                    dest = local_target(name, target)
                    assert dest is None or dest in names, (name, target)
        assert 'docs/HOW_TO_USE.md' in names and 'docs/parent-results.json' in names
    print('PASS bundled screenshots match current captures and bundled guide links resolve')
