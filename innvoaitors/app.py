from flask import Flask, render_template, request
from openai import OpenAI

app = Flask(__name__)

# Initialize OpenAI Client
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    explanation = ""
    quiz = ""

    if request.method == "POST":
        topic = request.form.get("topic")

        # Generate explanation
        explain_prompt = f"""
        Explain the Machine Learning concept '{topic}'
        in simple terms for beginners with examples.
        """

        response1 = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert AI tutor for Machine Learning."},
                {"role": "user", "content": explain_prompt}
            ]
        )

        explanation = response1.choices[0].message.content

        # Generate quiz questions
        quiz_prompt = f"""
        Create 3 multiple choice questions about '{topic}' in Machine Learning.
        Provide answers at the end.
        """

        response2 = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You generate quizzes for ML learners."},
                {"role": "user", "content": quiz_prompt}
            ]
        )

        quiz = response2.choices[0].message.content

        return render_template(
            "index.html",
            explanation=explanation,
            quiz=quiz,
            topic=topic
        )

    return render_template("index.html", explanation=explanation, quiz=quiz)


if __name__ == "__main__":
    app.run(debug=True)