from . import controllers
from . import models


def uninstall_hook(env):
    """Apps > Uninstall: tell BlooTrue, revoke the token, forget it.

    Widgets already on pages stop showing with the block's code, which is
    removed with the module; BlooTrue keeps the widgets themselves.
    """
    connect = env['blootrue.connect']
    connect._forget(event='uninstalled')
    connect._set('blootrue.api', '')
