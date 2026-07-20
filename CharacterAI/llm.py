import json
from openai import OpenAI

client = OpenAI()

SYSTEM_PROMPT = (
    "너는 사용자가 입력한 정보를 바탕으로 캐릭터 프로필을 생성하는 캐릭터 기획 전문가이다. "
    "반드시 지정된 JSON 형식으로만 응답하고, 다른 설명 문장은 절대 추가하지 마라."
)

PROFILE_JSON_TEMPLATE = """
{
  "이름": "",
  "성별": "",
  "나이": "",
  "생일": "",
  "직장": "",
  "성격": "",
  "MBTI": "",
  "취미": "",
  "특기": "",
  "말투": "",
  "좋아하는 것": "",
  "싫어하는 것": "",
  "직업 상세 설명": "",
  "대표 대사": "",
  "주요 사건": "",
  "인간 관계": "",
  "외형": {
    "체형": {
      "키": "",
      "몸무게": ""
    },
    "헤어스타일": "",
    "헤어색": "",
    "눈 모양": "",
    "눈 색": "",
    "피부색": ""
  }
}
"""


def generate_character_profile(name: str, age: str, gender: str, birthday: str, job: str) -> dict:
    user_prompt = f"""
다음 정보를 바탕으로 캐릭터 프로필을 생성하라.

이름: {name}
나이: {age}
성별: {gender}
생일: {birthday}
직장: {job}

아래 JSON 형식을 반드시 그대로 지켜서 응답하라.
{PROFILE_JSON_TEMPLATE}
"""

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content
    profile = json.loads(content)
    return profile
