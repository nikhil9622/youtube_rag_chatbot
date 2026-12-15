from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import NoTranscriptFound


def load_transcript(video_id):

    api = YouTubeTranscriptApi()

    try:
        fetched = api.fetch(video_id, languages=["en"])

    except NoTranscriptFound:
        transcript_list = api.list(video_id)

        transcript = transcript_list.find_transcript(["en", "hi"])

        if transcript.is_translatable:
            transcript = transcript.translate("en")

        fetched = transcript.fetch()

    text = " ".join(snippet.text for snippet in fetched)

    return text
