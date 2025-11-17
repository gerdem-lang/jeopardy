import streamlit as st

# Initialize game state
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'answered' not in st.session_state:
    st.session_state.answered = []

# All questions with exact answers from your list
questions = [
    # 100 points
    {"points": 100, "question": "This planet is known as the 'Red Planet.'", "answer": "What is Mars?"},
    {"points": 100, "question": "This animal is known as the 'King of the Jungle.'", "answer": "What is a lion?"},
    {"points": 100, "question": "This continent is the largest in the world.", "answer": "What is Asia?"},
    {"points": 100, "question": "This ocean is the biggest on Earth.", "answer": "What is the Pacific Ocean?"},
    {"points": 100, "question": "This country invented pizza.", "answer": "What is Italy?"},
    # 200 points
    {"points": 200, "question": "This city is the capital of Japan.", "answer": "What is Tokyo?"},
    {"points": 200, "question": "This instrument has black and white keys.", "answer": "What is a piano?"},
    {"points": 200, "question": "This famous painting shows a woman with a mysterious smile.", "answer": "What is the Mona Lisa?"},
    {"points": 200, "question": "This gas do plants use to make food?", "answer": "What is carbon dioxide?"},
    {"points": 200, "question": "This scientist developed the theory of relativity.", "answer": "Who is Albert Einstein?"},
    # 300 points
    {"points": 300, "question": "This river is the longest in the world.", "answer": "What is the Nile?"},
    {"points": 300, "question": "This country has the largest population in the world.", "answer": "What is China?"},
    {"points": 300, "question": "This metal is liquid at room temperature.", "answer": "What is mercury?"},
    {"points": 300, "question": "This language has the most native speakers globally.", "answer": "What is Mandarin Chinese?"},
    {"points": 300, "question": "This planet is closest to the Sun.", "answer": "What is Mercury?"},
    # 400 points
    {"points": 400, "question": "This war was fought between the North and the South regions of the United States.", "answer": "What is the American Civil War?"},
    {"points": 400, "question": "This scientist discovered gravity after observing a falling apple.", "answer": "Who is Isaac Newton?"},
    {"points": 400, "question": "This European city is known for its canals and gondolas.", "answer": "What is Venice?"},
    {"points": 400, "question": "This continent has the most countries.", "answer": "What is Africa?"},
    {"points": 400, "question": "This element has the chemical symbol 'O.'", "answer": "What is oxygen?"},
    # 500 points
    {"points": 500, "question": "This ancient wonder was located in Babylon and may have never truly existed.", "answer": "What are the Hanging Gardens?"},
    {"points": 500, "question": "This country is both in Europe and Asia.", "answer": "What is Turkey?"},
    {"points": 500, "question": "This scientist proposed the three laws of motion.", "answer": "Who is Isaac Newton?"},
    {"points": 500, "question": "This island nation is the largest in the world.", "answer": "What is Greenland?"},
    {"points": 500, "question": "This empire was ruled by Genghis Khan.", "answer": "What is the Mongol Empire?"},
]

# Title
st.title("🎮 JEOPARDY GAME")
st.write(f"**Score: ${st.session_state.score}** | Questions Answered: {len(st.session_state.answered)}/25")
st.markdown("---")

# Show all questions
for i, q in enumerate(questions):
    if i not in st.session_state.answered:
        st.subheader(f"${q['points']} - Question {i+1}")
        st.info(q['question'])
        
        # Answer input
        user_answer = st.text_input(f"Your answer:", key=f"input_{i}")
        
        if st.button(f"Submit Answer", key=f"btn_{i}"):
            # Clean up answers for comparison
            correct = q['answer'].lower().replace("what is ", "").replace("who is ", "").replace("what are ", "").replace("?", "").strip()
            user = user_answer.lower().replace("what is ", "").replace("who is ", "").replace("what are ", "").replace("?", "").strip()
            
            # Check answer
            if correct in user or user in correct:
                st.session_state.score += q['points']
                st.session_state.answered.append(i)
                st.success(f"✅ Correct! The answer is: {q['answer']} | +${q['points']}")
                st.balloons()
                st.rerun()
            else:
                st.session_state.answered.append(i)
                st.error(f"❌ Wrong! The correct answer was: {q['answer']}")
                st.rerun()
        
        st.markdown("---")

# Game over
if len(st.session_state.answered) == 25:
    st.success(f"🎉 Game Complete! Final Score: ${st.session_state.score} out of $7,500")
    if st.button("Play Again"):
        st.session_state.score = 0
        st.session_state.answered = []
        st.rerun()