"""
Alpha Ghost Studio - Central Task Router
Manages the orchestration of animation cycles and live news updates.
"""
import time
import logging
from src.engine.core_engine import AlphaGhostEngine
from src.engine.live_feed_handler import LiveFeedHandler

# Configure logging for production monitoring
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("AlphaGhostSystem")

class TaskRouter:
    """
    Routes production tasks between Animation generation and Live Feed streaming.
    """
    def __init__(self):
        self.studio = AlphaGhostEngine()
        self.streamer = LiveFeedHandler()

    def execute_task(self, task_type: str):
        """
        Executes specific tasks based on the provided task_type.
        """
        if task_type == "animation":
            logger.info("Task Router: Activating Animation Engine...")
            self.studio.run_production_cycle(episode_id="daily_animation", content_type="animation")
            self.streamer.stream_live_data(duration_minutes=17)
            
        elif task_type == "news_update":
            logger.info("Task Router: Activating Live Data/News Stream...")
            self.streamer.stream_live_data(duration_minutes=17, feed_type="global_news")

    def run_full_day(self):
        """
        Runs the daily production loop: 1 Animation + 2 News updates.
        """
        # Execute Animation Session
        self.execute_task("animation")
        
        # Execute News Update Sessions
        for i in range(1, 3):
            logger.info(f"Executing News Cycle {i}/2...")
            self.execute_task("news_update")
            time.sleep(3600)  # One hour delay between updates

if __name__ == "__main__":
    router = TaskRouter()
    while True:
        try:
            router.run_full_day()
            logger.info("Daily cycle complete. Entering 6-hour cooldown period.")
            time.sleep(21600)  # 6-hour sleep
        except Exception as e:
            logger.error(f"Critical error in execution cycle: {e}. Retrying in 60s...")
            time.sleep(60)
