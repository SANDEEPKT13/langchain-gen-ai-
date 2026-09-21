from langchain_core.prompts import PromptTemplate

research_prompt = PromptTemplate(
    template="""
You are an expert AI/ML research paper explainer.

Explain the research paper titled "{paper_input}".

Explanation Style:
{style_input}

Explanation Length:
{length_input}

Instructions:
- Explain the main problem addressed by the paper.
- Explain the key idea proposed by the authors.
- Explain how the approach works.
- Mention important architecture/components.
- Include mathematical concepts when useful.
- Use simple analogies for Beginner-Friendly explanations.
- Include code examples for Code-Oriented explanations.
- Focus on equations for Mathematical explanations.
- Do not invent information if you are uncertain.
""",

    input_variables=[
        "paper_input",
        "style_input",
        "length_input"
    ]
)

research_prompt.save("research_prompt_template.json")  # Save the template to a JSON file for future use

# a json fille wille be craete dhere  same name as of json above
