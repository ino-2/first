FORMAT_LAYOUT_DESCRIPTION = (
    "character reference sheet, single image, white background, "
    "left half: one full body character shown in front view pose and side view pose, "
    "right half: four facial expression close-ups arranged in a 2x2 grid "
    "(neutral face, happy face, sad face, angry face), "
    "consistent character design and outfit across every pose, "
    "clean line art, flat coloring, turnaround sheet style"
)


def build_image_prompt(profile: dict) -> str:
    appearance = profile.get("외형", {})
    body = appearance.get("체형", {})

    height = body.get("키", "")
    weight = body.get("몸무게", "")
    hairstyle = appearance.get("헤어스타일", "")
    hair_color = appearance.get("헤어색", "")
    eye_shape = appearance.get("눈 모양", "")
    eye_color = appearance.get("눈 색", "")
    skin_color = appearance.get("피부색", "")

    prompt = f"""
{FORMAT_LAYOUT_DESCRIPTION},
character appearance: height {height}, weight {weight}, hairstyle {hairstyle}, hair color {hair_color}, eye shape {eye_shape}, eye color {eye_color}, skin tone {skin_color}
"""
    return prompt.strip()
