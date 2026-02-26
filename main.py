from uptrain import EvalLLM, Evals, Settings
import json

def main():
    data = [{
        "question": [
            "Which is the most popular global sport?",
            "Who created the Python language?",
        ],
        "context": [
            "The popularity of sports can be measured in various ways, including TV viewership, social media presence, number of participants, and economic impact. Football is undoubtedly the world's most popular sport with major events like the FIFA World Cup and sports personalities like Ronaldo and Messi, drawing a followership of more than 4 billion people.",
            "Python, created by Guido van Rossum in the late 1980s, is a high-level general-purpose programming language. Its design philosophy emphasizes code readability, and its language constructs aim to help programmers write clear, logical code for both small and large-scale software projects.",
        ],
        "response": [
            "Football is the most popular sport with around 4 billion followers worldwide",
            "Python language was created by Guido van Rossum.",
        ],
    }]

    settings = Settings(model='ollama/gpt-oss:120b-cloud')
    eval_llm = EvalLLM(settings)
    results = eval_llm.evaluate(
        data=data,
        checks=[Evals.CONTEXT_RELEVANCE, Evals.FACTUAL_ACCURACY, Evals.RESPONSE_COMPLETENESS]
    )

    print(json.dumps(results, indent=3))


if __name__ == "__main__":
    main()
