from services.cache_service import get_history


def refresh_history_combo(combo):
    combo.set("")
    combo.focus()
    combo.configure(values=get_history())
