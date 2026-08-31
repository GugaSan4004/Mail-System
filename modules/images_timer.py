import os
import time
import threading

from pathlib import Path
from datetime import datetime

class Clock(threading.Thread):
    def __init__(self, folder):
        super().__init__()
        self.FOLDER = folder
        self.daemon = True
        self.running = True
        self.last_execution = -1

    def run(self):
        print("> Clock for temp images has been initiated!")
        while True:
            now = datetime.now()
            weekday = now.weekday()
            if (now.hour >= 6 and weekday == 0) and self.last_execution != weekday:
                self.last_execution = weekday
                for filename in (self.FOLDER / "pictures" / "temp").iterdir():
                    if filename.is_file() and os.stat(filename).st_mtime < (time.time() - (30 * 24 * 3600)):
                        if ".docx" not in str(filename).lower() and ".pdf" not in str(filename).lower() and ".db" not in str(filename).lower() :
                            try:
                                print(f"Deleted: {filename} (Modified: {datetime.fromtimestamp(os.stat(filename).st_mtime).strftime('%Y-%m-%d')})")
                                os.remove(filename)
                            except OSError as e:
                                print(f"Error: {e}")
            time.sleep(60 * 60)