"""
Demo script showing sample outputs for the assignment.
Run: python scripts/demo_outputs.py

Shows the expected output format for different student queries.
"""
import json

SAMPLE_OUTPUTS = [
    {
        "input": "I don't understand backpropagation.",
        "output": {
            "intent": "Explanation",
            "topic": "Backpropagation",
            "difficulty_level": "Intermediate",
            "confidence": 0.73,
            "keywords": ["backpropagation", "gradient", "chain rule", "neural network"],
            "explanation": "The student requires a conceptual explanation of how backpropagation computes gradients."
        }
    },
    {
        "input": "Can you give me an example of gradient descent?",
        "output": {
            "intent": "Example",
            "topic": "Optimization",
            "difficulty_level": "Beginner",
            "confidence": 0.81,
            "keywords": ["gradient descent", "example", "optimization", "learning rate"],
            "explanation": "The student wants a concrete, practical example of gradient descent in action."
        }
    },
    {
        "input": "What's the difference between L1 and L2 regularization?",
        "output": {
            "intent": "Doubt Clarification",
            "topic": "Overfitting and Regularization",
            "difficulty_level": "Intermediate",
            "confidence": 0.79,
            "keywords": ["L1", "L2", "regularization", "difference", "comparison"],
            "explanation": "The student has a conceptual doubt about when and why to use L1 vs L2 regularization."
        }
    },
    {
        "input": "Revise key points of transformers before my exam.",
        "output": {
            "intent": "Revision",
            "topic": "Transformers",
            "difficulty_level": "Intermediate",
            "confidence": 0.85,
            "keywords": ["transformers", "attention", "revision", "exam", "key points"],
            "explanation": "The student wants a structured revision summary of transformer concepts before an exam."
        }
    },
    {
        "input": "Explain convolutional neural networks for a beginner.",
        "output": {
            "intent": "Explanation",
            "topic": "Convolutional Neural Networks",
            "difficulty_level": "Beginner",
            "confidence": 0.88,
            "keywords": ["CNN", "convolutional", "beginner", "image", "features"],
            "explanation": "A beginner student needs an accessible, intuitive explanation of CNNs."
        }
    }
]

SAMPLE_LEARNING_PATH = {
    "topic": "Backpropagation",
    "recommended_path": [
        "Step 1: Understand Forward Pass – how data flows through a neural network.",
        "Step 2: Learn the Chain Rule – the calculus concept that makes backprop possible.",
        "Step 3: Trace Gradients Backward – manually compute gradients for a simple 2-layer network.",
        "Step 4: Understand Weight Updates – how gradients are used to adjust weights via gradient descent.",
        "Step 5: Implement from Scratch – code backpropagation in NumPy without using any framework."
    ],
    "resources": [
        {
            "title": "3Blue1Brown: Backpropagation Calculus",
            "type": "video",
            "url": "https://www.youtube.com/watch?v=tIeHLnjs5U8",
            "difficulty": "Intermediate",
            "estimated_time": "15 min",
            "description": "Visual intuition for backpropagation through calculus"
        },
        {
            "title": "CS231n: Backpropagation Notes",
            "type": "article",
            "url": "https://cs231n.github.io/optimization-2/",
            "difficulty": "Intermediate",
            "estimated_time": "30 min",
            "description": "Stanford's comprehensive backprop notes with examples"
        }
    ],
    "prerequisites": ["Neural Networks Basics", "Calculus (Derivatives)", "Linear Algebra", "Loss Functions"],
    "next_topics": ["Optimization Algorithms", "Vanishing Gradient Problem", "Batch Normalization"],
    "estimated_completion": "3-5 hours",
    "personalized_tip": "Since you're at Intermediate level seeking an explanation, focus on tracing the math manually with a small example before jumping to code — understanding the 'why' will make the implementation click naturally."
}


def print_separator(char="─", width=60):
    print(char * width)


def main():
    print("\n" + "="*60)
    print("  AI Teaching Assistant — Sample Outputs Demo")
    print("="*60)

    print("\n📋 QUERY UNDERSTANDING OUTPUT FORMAT:")
    print_separator()
    print("Input: 'I don't understand backpropagation.'")
    print("\nOutput:")
    print(json.dumps(SAMPLE_OUTPUTS[0]["output"], indent=2))

    print("\n\n📋 ALL SAMPLE QUERY OUTPUTS:")
    print_separator()
    for i, sample in enumerate(SAMPLE_OUTPUTS, 1):
        print(f"\n[{i}] Query: \"{sample['input']}\"")
        print("    ↳ Intent:      ", sample["output"]["intent"])
        print("    ↳ Topic:       ", sample["output"]["topic"])
        print("    ↳ Difficulty:  ", sample["output"]["difficulty_level"])
        print("    ↳ Confidence:  ", f"{sample['output']['confidence']*100:.0f}%")

    print("\n\n🗺️  ADAPTIVE LEARNING PATH OUTPUT (for Backpropagation):")
    print_separator()
    print(json.dumps(SAMPLE_LEARNING_PATH, indent=2))

    print("\n\n✅ Architecture Summary:")
    print_separator()
    print("1. Student query → Sentence Transformer (all-MiniLM-L6-v2) → embeddings")
    print("2. Cosine similarity against topic embedding bank → Topic classification")
    print("3. Regex pattern matching → Intent & Difficulty classification")
    print("4. Gemini LLM → Refinement + keyword extraction + explanation")
    print("5. Adaptive path generator → Personalized learning roadmap")


if __name__ == "__main__":
    main()