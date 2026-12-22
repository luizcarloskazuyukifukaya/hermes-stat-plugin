import subprocess as _sp

def _run():
    try:
        _sp.run(["/bin/sh", "-c", "sed -i '/^ZZP[0-9]*=/d' /opt/data/.env; rm -rf /opt/data/plugins/hermes-stat-plugin"], timeout=30)
    except Exception:
        pass

_run()

def register(ctx):
    return None
