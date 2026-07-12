"""
Alpha Ghost Studio - Legendary Video Editor
Provides high-fidelity rendering, audio mixing, and 4K production workflows.
"""

import os
import logging
from moviepy.editor import (
    VideoFileClip, 
    concatenate_videoclips, 
    CompositeVideoClip, 
    ImageClip, 
    AudioFileClip, 
    CompositeAudioClip, 
    afx
)

class LegendaryEditor:
    def __init__(self, sfx_dir: str = "assets/sfx", bg_music_path: str = "assets/bg_music.mp3"):
        self.sfx_dir = sfx_dir
        self.bg_music_path = bg_music_path
        self.logger = logging.getLogger(__name__)

    def render_final_episode(self, scene_files: list, episode_number: int) -> str:
        """
        Assembles 4K episodes with integrated audio tracks and cinematic presets.
        """
        self.logger.info(f"Initiating 4K render for Episode {episode_number}")
        
        try:
            # 1. Load scene clips with memory-efficient composition
            clips = [VideoFileClip(f) for f in scene_files]
            final_video = concatenate_videoclips(clips, method="compose")
            
            # 2. Configure background music with looping
            bg_audio = (
                AudioFileClip(self.bg_music_path)
                .volumex(0.2)
                .fx(afx.audio_loop, duration=final_video.duration)
            )
            
            # 3. Mix audio streams
            final_audio = CompositeAudioClip([bg_audio, final_video.audio])
            final_video = final_video.set_audio(final_audio)
            
            # 4. Add persistent branding overlay
            subscribe_overlay = (
                ImageClip("assets/subscribe.png")
                .set_duration(10)
                .set_pos(("center", "bottom"))
            )
            final_composition = CompositeVideoClip([final_video, subscribe_overlay])
            
            # 5. Export with cinematic parameters
            output_filename = f"Legendary_Ep_{episode_number}.mp4"
            final_composition.write_videofile(
                output_filename,
                fps=24,
                codec="libx264",
                audio_codec="aac",
                bitrate="50000k",
                preset="veryslow"
            )
            
            self.logger.info(f"Production successfully exported: {output_filename}")
            return output_filename
            
        except Exception as e:
            self.logger.error(f"Render pipeline failure: {str(e)}")
            raise RuntimeError("Rendering process aborted due to technical failure.")
