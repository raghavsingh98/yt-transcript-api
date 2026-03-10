from flask import Flask, request, jsonify
from youtube_transcript_api import YouTubeTranscriptApi

app = Flask(__name__)

@app.route('/transcript', methods=['GET'])
def get_transcript():
    video_id = request.args.get('video_id')
    lang = request.args.get('lang', 'en')
    
    if not video_id:
        return jsonify({'error': 'video_id required'}), 400
    
    try:
        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
        
        try:
            transcript = transcript_list.find_transcript([lang])
        except:
            transcript = transcript_list.find_transcript(['en'])
        
        data = transcript.fetch()
        
        full_text = ' '.join([entry['text'] for entry in data])
        
        return jsonify({
            'video_id': video_id,
            'transcript': full_text,
            'segments': data,
            'language': lang
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'video_id': video_id
        }), 404

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
