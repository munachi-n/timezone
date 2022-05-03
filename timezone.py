from datetime import datetime, timezone, timedelta

class TimeZoneUtil:
    @staticmethod
    def utcnow():
        return datetime.now(timezone.utc)
    
    @staticmethod
    def to_utc(dt):
        return dt.astimezone(timezone.utc)
    
    @staticmethod
    def from_utc(dt, offset_hours=0):
        offset = timedelta(hours=offset_hours)
        return dt.replace(tzinfo=timezone.utc).astimezone(timezone(offset))
    
    @staticmethod
    def convert(dt, from_tz, to_tz):
        return dt.astimezone(to_tz)
    
    @staticmethod
    def get_timezone_offset(tz_name):
        now = datetime.now()
        offset = now.astimezone(tz_name).utcoffset()
        return offset.total_seconds() / 3600 if offset else 0
    
    @staticmethod
    def format_iso(dt):
        return dt.isoformat()
    
    @staticmethod
    def format_unix(dt):
        return int(dt.timestamp())
    
    @staticmethod
    def from_unix(timestamp):
        return datetime.fromtimestamp(timestamp, tz=timezone.utc)
