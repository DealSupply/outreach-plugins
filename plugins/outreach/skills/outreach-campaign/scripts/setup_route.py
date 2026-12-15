"""Lokale Entscheidungshilfe. Gibt nur einen nächsten Schritt aus, ruft kein Werkzeug auf."""
import json
import sys


REQUIRED = frozenset({
    'start_campaign_setup', 'get_campaign_setup', 'update_campaign_setup',
    'read_setup_website', 'suggest_setup_openers', 'generate_campaign_setup',
})


def route(*, tools, features, intent, can_read=False, can_write=False, workspace_ok=False,
          campaign_id=None, setup_path=None, setup_state=None, error=None,
          active=False, generated=None, ready=False, missing=None, start_unclear=False,
          workspace_matches=True, generation_failed=False):
    """Nur bestätigte Fakten einsetzen. Ein Rückgabewert ist nie eine Zustimmung."""
    if intent == 'local':
        return 'briefing'
    if intent not in ('new', 'custom', 'resume', 'named', 'change'):
        return 'clarify'
    if workspace_ok is not True or workspace_matches is not True or can_read is not True:
        return 'stop_access'
    if error in ('access_denied', 'insufficient_scope', 'workspace_read_only', 'workspace_mismatch',
                 'campaign_not_found', 'forbidden', 'unauthorized'):
        return 'stop_access'
    if start_unclear:
        return 'check_existing'
    if campaign_id is not None and (type(campaign_id) is not int or campaign_id < 1):
        return 'check_existing'
    if intent in ('named', 'resume', 'change') and campaign_id is None:
        return 'check_existing'
    if can_write is not True:
        return 'read_only'
    if setup_state == 'released' or error == 'released':
        return 'existing_only' if campaign_id else 'check_existing'
    if error == 'generation_running' or active:
        return 'wait' if campaign_id else 'check_existing'
    if error in ('setup_not_found', 'station_disabled'):
        if campaign_id:
            return 'check_existing' if setup_path == 'assistant' else 'existing_only'
        if error == 'station_disabled' and intent == 'new':
            return 'check_existing'
        return 'stop_error'
    if error:
        return 'stop_error'
    if (setup_path is not None or setup_state is not None) and not campaign_id:
        return 'check_existing'
    if campaign_id and setup_path == 'ai':
        return 'named_blueprint'
    if campaign_id and setup_path != 'assistant':
        if intent == 'named':
            return 'check_existing'
        return 'existing_only' if intent == 'change' else 'check_existing'
    if intent == 'custom':
        return 'check_existing' if campaign_id else 'blueprint'
    if not isinstance(features, (tuple, list, set, frozenset)) or not isinstance(tools, (tuple, list, set, frozenset)):
        return 'app_only' if campaign_id else 'blueprint'
    if 'campaign_setup' not in features or not REQUIRED.issubset(tools):
        return 'app_only' if campaign_id else 'blueprint'
    if not campaign_id:
        return 'offer_start' if intent == 'new' else 'check_existing'
    if setup_state != 'open':
        return 'check_existing'
    if generation_failed:
        return 'review_errors'
    if not isinstance(missing, list) or active is not False:
        return 'read_same_id'
    if missing:
        return 'ask_missing'
    if generated is True:
        if ready is not True:
            return 'review_errors'
        return 'offer_release' if 'release_campaign' in tools else 'app_only'
    if ready or generated is not False:
        return 'read_same_id'
    return 'offer_generation'


if __name__ == '__main__':
    try:
        print(route(**json.load(sys.stdin)))
    except (ValueError, TypeError, KeyError):
        sys.exit('Unklarer Stand. Nur lesend prüfen.')
