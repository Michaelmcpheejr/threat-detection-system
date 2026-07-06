class DashboardModule:
    def __init__(self, db):
        self.db = db
    
    def get_metrics(self):
        pass
    
    def get_recent_alerts(self, limit=20):
        pass
    
    def get_alert_statistics(self):
        pass
