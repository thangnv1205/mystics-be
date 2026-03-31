import os
import json
import requests

class AstrologyConsultantService:
    @staticmethod
    def get_interpretation(four_pillars_data):
        api_key = os.environ.get('GEMINI_API_KEY')
        
        prompt = f"""
        Bạn là một chuyên gia tử vi, bát tự và mệnh lý học tên là Mysticím. 
        Hãy phân tích lá số bát tự sau đây và đưa ra lời bình theo các khía cạnh: 
        1. Tổng quan tính cách
        2. Sự nghiệp & Tài Lộc
        3. Tình duyên & Gia đạo
        
        Dữ liệu lá số:
        {json.dumps(four_pillars_data, ensure_ascii=False, indent=2)}
        
        Yêu cầu: Viết ngắn gọn, súc tích, văn phong huyền học nhưng hiện đại và tích cực. Chỉ trả về nội dung text, không dùng markdown code block.
        """

        if not api_key:
            # Fallback for when API Key is not set
            return (
                "Lưu ý: Bạn chưa cấu hình GEMINI_API_KEY. Đây là nội dung mẫu.\n\n"
                "1. Tổng quan tính cách: Bản mệnh có Cách cục rõ ràng, ngũ hành có sự cân bằng nhất định. "
                "Tuy nhiên cần chú ý rèn luyện bản thân để phát huy tối đa tiềm lực.\n\n"
                "2. Sự nghiệp & Tài Lộc: Vận trình sự nghiệp có nhiều điểm sáng vào các Đại Vận giữa đời. "
                "Cần chớp thời cơ và xây dựng quan hệ tốt.\n\n"
                "3. Tình duyên & Gia đạo: Đường tình duyên khá êm đềm, dẫu có đôi lúc trắc trở nhưng cuối cùng "
                "sẽ tìm được bến đỗ bình yên."
            )

        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {
                    "temperature": 0.7,
                    "maxOutputTokens": 1024,
                }
            }
            headers = {'Content-Type': 'application/json'}
            
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            
            data = response.json()
            if "candidates" in data and len(data["candidates"]) > 0:
                text_content = data["candidates"][0]["content"]["parts"][0]["text"]
                return text_content.strip()
            else:
                return "AI không thể luận giải lúc này."
                
        except Exception as e:
            return f"Lỗi khi kết nối tới AI: {str(e)}"
