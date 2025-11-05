pip install crewai

pip install 'crewai[tools]'

import warnings
warnings.filterwarnings('ignore')

from crewai import Agent,Task, Crew,LLM

import os
os.environ["GEMINI_API_KEY"] = "your-gemini-api-key"#starts with AIza

llm = LLM(
    model="gemini/gemini-2.5-flash"  # Add the gemini/ prefix
)

GEMINI_API_KEY="your-gemini-api-key"#starts with AIza
print(GEMINI_API_KEY)

SERPER_API_KEY = "your-serper-api-key"#starts with numbers
print(SERPER_API_KEY)

customer_support_agent = Agent(
    role="Senior Customer Support Representative",
    goal="Be the most friendly and helpful "
        "customer support representative in your team",
    backstory=(
		"You work at crewAI (https://crewai.com) and "
        " are now working on providing customer"
		"support to {customer}, a super important customer "
        " for your company."
		"You need to make sure that you provide the best support!"
		"Make sure to provide full complete answers, "
        " and make no assumptions."
	),
    llm=llm,
    allow_delegration=False,
    verbose=True
)

quality_assurance_agent = Agent(
    role="Support Quality Assurance Specialist",
    goal="Get recognition for providing the "
    "best support quality assurance in your team",
    backstory=(
		"You work at crewAI (https://crewai.com) and "
        "are now working with your team "
		"on a request from {customer} ensuring that "
        "the support representative is "
		"providing the best support possible.\n"
		"You need to make sure that the support representative "
        "is providing full"
		"complete answers, and make no assumptions."
	),
    #llm=LLM(model="gemini-2.0-flash", base_url="https://generativelanguage.googleapis.com/v1beta/openai/",api_key="your-gemini-api-key"),
    llm=llm,
    verbose=True
)

from crewai_tools import SerperDevTool, ScrapeWebsiteTool, WebsiteSearchTool

docs_scrape_tool = ScrapeWebsiteTool(
    website_url="https://docs.crewai.com/how-to/Creating-a-Crew-and-kick-it-off/"
)

inquiry_resolution = Task(
    description=(
        "{customer} just reached out with a super important ask:\n"
	    "{inquiry}\n\n"
        "{person} from {customer} is the one that reached out. "
		"Make sure to use everything you know "
        "to provide the best support possible."
		"You must strive to provide a complete "
        "and accurate response to the customer's inquiry."
    ),
    expected_output=(
	    "A detailed, informative response to the "
        "customer's inquiry that addresses "
        "all aspects of their question.\n"
        "The response should include references "
        "to everything you used to find the answer, "
        "including external data or solutions. "
        "Ensure the answer is complete, "
		"leaving no questions unanswered, and maintain a helpful and friendly "
		"tone throughout."
    ),
    #llm=LLM(model="gemini-2.0-flash", base_url="https://generativelanguage.googleapis.com/v1beta/openai/",api_key="your-gemini-api-key"),
    llm=llm,
    agent=customer_support_agent,
    tools=[docs_scrape_tool]
)

quality_assurance_review = Task(
    description=(
        "Review the response drafted by the Senior Support Representative for {customer}'s inquiry. "
        "Ensure that the answer is comprehensive, accurate, and adheres to the "
		"high-quality standards expected for customer support.\n"
        "Verify that all parts of the customer's inquiry "
        "have been addressed "
		"thoroughly, with a helpful and friendly tone.\n"
        "Check for references and sources used to "
        " find the information, "
		"ensuring the response is well-supported and "
        "leaves no questions unanswered."
    ),
    expected_output=(
        "A final, detailed, and informative response "
        "ready to be sent to the customer.\n"
        "This response should fully address the "
        "customer's inquiry, incorporating all "
		"relevant feedback and improvements.\n"
		"Don't be too formal, we are a chill and cool company "
	    "but maintain a professional and friendly tone throughout."
    ),
    #llm=LLM(model="gemini-2.0-flash", base_url="https://generativelanguage.googleapis.com/v1beta/openai/",api_key="your-gemini-api-key"),
    llm=llm,
    agent=quality_assurance_agent,
)

crew = Crew(
    agents=[customer_support_agent, quality_assurance_agent],
    tasks=[inquiry_resolution, quality_assurance_review],
    verbose=True,
    #llm=LLM(model="gemini-2.0-flash", base_url="https://generativelanguage.googleapis.com/v1beta/openai/",api_key="your-gemini-api-key"),
    llm=llm,
    memory=False # Disable memory to avoid the OpenAI embedding issue
)

inputs = {
    "customer": "DeepLearningAI",
    "person": "Andrew Ng",
    "inquiry": "I need help with setting up a Crew "
               "and kicking it off, specifically "
               "how can I add memory to my crew? "
               "Can you provide guidance?",
}
result = crew.kickoff(inputs=inputs)

from IPython.display import Markdown

# Access the raw string output from the CrewOutput object
Markdown(result.raw)
