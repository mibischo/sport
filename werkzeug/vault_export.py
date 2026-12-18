"""Bereitet stand.md als Notiz für den Obsidian-Vault 'training' vor.

    python werkzeug/vault_export.py
Schreibt ../vault/Stand.md (neben dem Repo) und gibt den SHA-256 aus. Hochladen dann mit
MyVault write_note(vault='training', path='Stand.md', overwrite=True,
content='sha256:<hash>:<pfad>').
"""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'stand.md'), encoding='utf-8').read()
kopf = ("---\ntags: [training, stand]\nquelle: GitHub mibischo/sport/stand.md "
        "(Kopie, wird bei jeder Auswertung überschrieben)\n---\n")
src = src.replace('# Aktueller Stand', '# Aktueller Stand\n\nZurück zur [[Übersicht]] · Regeln in [[Regeln]]', 1)
ziel = os.path.abspath(os.path.join(HERE, '..', '..', 'vault', 'Stand.md'))
os.makedirs(os.path.dirname(ziel), exist_ok=True)
data = (kopf + src).encode('utf-8')
open(ziel, 'wb').write(data)
print('sha256:%s:%s' % (hashlib.sha256(data).hexdigest(), ziel))
