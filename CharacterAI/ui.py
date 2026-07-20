import streamlit as st

from llm import generate_character_profile
from prompt_generator import build_image_prompt
from image_generator import generate_character_image


def render_profile(profile: dict) -> None:
    st.subheader("캐릭터 프로필")
    st.write(f"이름: {profile.get('이름', '')}")
    st.write(f"성별: {profile.get('성별', '')}")
    st.write(f"나이: {profile.get('나이', '')}")
    st.write(f"생일: {profile.get('생일', '')}")
    st.write(f"직장: {profile.get('직장', '')}")
    st.write(f"성격: {profile.get('성격', '')}")
    st.write(f"MBTI: {profile.get('MBTI', '')}")
    st.write(f"취미: {profile.get('취미', '')}")
    st.write(f"특기: {profile.get('특기', '')}")
    st.write(f"말투: {profile.get('말투', '')}")
    st.write(f"좋아하는 것: {profile.get('좋아하는 것', '')}")
    st.write(f"싫어하는 것: {profile.get('싫어하는 것', '')}")
    st.write(f"직업 상세 설명: {profile.get('직업 상세 설명', '')}")
    st.write(f"대표 대사: {profile.get('대표 대사', '')}")
    st.write(f"주요 사건: {profile.get('주요 사건', '')}")
    st.write(f"인간 관계: {profile.get('인간 관계', '')}")

    appearance = profile.get("외형", {})
    body = appearance.get("체형", {})
    st.write("외형")
    st.write(f"- 키: {body.get('키', '')}")
    st.write(f"- 몸무게: {body.get('몸무게', '')}")
    st.write(f"- 헤어스타일: {appearance.get('헤어스타일', '')}")
    st.write(f"- 헤어색: {appearance.get('헤어색', '')}")
    st.write(f"- 눈 모양: {appearance.get('눈 모양', '')}")
    st.write(f"- 눈 색: {appearance.get('눈 색', '')}")
    st.write(f"- 피부색: {appearance.get('피부색', '')}")


def main() -> None:
    st.title("AI 캐릭터 생성기")

    name = st.text_input("이름")
    age = st.text_input("나이")
    gender = st.text_input("성별")
    birthday = st.text_input("생일")
    job = st.text_input("직장")

    if st.button("캐릭터 생성"):
        if not (name and age and gender and birthday and job):
            st.warning("이름, 나이, 성별, 생일, 직장을 모두 입력하라.")
            return

        with st.spinner("캐릭터 프로필 생성 중..."):
            profile = generate_character_profile(name, age, gender, birthday, job)

        render_profile(profile)

        with st.spinner("캐릭터 이미지 생성 중..."):
            image_prompt = build_image_prompt(profile)
            image = generate_character_image(image_prompt)

        st.subheader("캐릭터 디자인")
        st.image(image)
