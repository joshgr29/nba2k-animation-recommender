from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound, VideoUnavailable, RequestBlocked, IpBlocked
import re


api = YouTubeTranscriptApi()

video_id = "wxUAM7ZfSdI"

def get_transcript(video_id, languages=None):

    if languages is None:
        languages = ["en"]    
    
    try:
        transcript = api.fetch(video_id, languages=languages)
    except TranscriptsDisabled:
        raise RuntimeError("Subtitles unavailable or deleted") from None
    except NoTranscriptFound:
        raise RuntimeError("No transcription found") from None
    except VideoUnavailable:
        raise RuntimeError("Video unavailable") from None
    except IpBlocked:
        raise RuntimeError("IP blocked") from None
    except RequestBlocked:
        raise RuntimeError("Request blocked") from None
    
        

    transcript_final_list = []

    for snippet in transcript:
        transcript_final_list.append(snippet.text)

    transcript_final = " ".join(transcript_final_list)


    transcript_final = re.sub(r"\[.*?\]", " ", transcript_final)
    transcript_final = re.sub(r"\s+", " ", transcript_final)
    transcript_final = transcript_final.strip()

    return transcript_final

if __name__ == "__main__":
    test = get_transcript(video_id)
    print(test)