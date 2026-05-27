import pandas as pd
from supabase import create_client, Client
from services.config import settings

class Repo:
    def __init__(self):
        self.client: Client | None = None
        if settings.supabase_url and settings.supabase_service_role_key:
            self.client = create_client(settings.supabase_url, settings.supabase_service_role_key)

    def healthy(self) -> bool:
        return self.client is not None

    def save_snapshot(self, table: str, rows: list[dict]):
        if not self.client or not rows:
            return
        self.client.table(table).upsert(rows).execute()

    def load_scanner_view(self, view_name: str) -> pd.DataFrame:
        if not self.client:
            return pd.DataFrame()
        res = self.client.table(view_name).select('*').execute()
        return pd.DataFrame(res.data)

repo = Repo()
