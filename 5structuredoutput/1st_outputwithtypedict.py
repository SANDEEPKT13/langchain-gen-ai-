from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict ,Annotated,Optional

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# Schema
class Review(TypedDict):
    key_themes : Annotated[list[str], "A list of key themes or topics mentioned in the review"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[str, "The sentiment of the review (positive, negative, or neutral)"]
    pros: Annotated[Optional[list[str]], "A list of positive aspects or advantages mentioned in the review"]
    cons: Annotated[Optional[list[str]], "A list of negative aspects or disadvantages mentioned in the review"]

structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
"""
I have been using the Xiaomi 14 for about three months, and my
experience has been mostly positive, although there are several
things that could be improved.

The phone performs extremely well in everyday use. Apps open quickly,
multitasking is smooth, and even demanding games run without noticeable
lag. The AMOLED display is bright, sharp, and has excellent colors.
Battery life easily lasts me an entire day, and the fast charging is
one of my favorite features because I can charge the phone significantly
in just a few minutes.

The camera performs very well during the daytime and produces detailed
photos with good colors. However, low-light photography is inconsistent,
and sometimes images look overly processed.

While the hardware feels premium, the software experience is not as
polished. There are several pre-installed applications that I don't use,
and I occasionally receive unnecessary recommendations and notifications.
I also noticed a few minor bugs after a recent software update.

Compared with similarly priced Samsung and Apple phones, Xiaomi provides
excellent hardware for the money. However, Samsung and Apple still offer
a more refined software experience, longer and more reliable software
support, and a stronger ecosystem.

Overall, I am satisfied with the phone because performance, display,
battery life, and charging speed are more important to me than the
software issues. I would recommend it to someone looking for strong
hardware and good value, but users who prioritize clean software and
long-term support may prefer other brands.
"""
)

print(result)









# ============================================================
# STRUCTURED OUTPUT USING TypedDict + ChatGroq
# ============================================================


# ChatGroq -> LangChain integration for using Groq models
from langchain_groq import ChatGroq

# Used to load environment variables from .env file
# Example: GROQ_API_KEY=your_key
from dotenv import load_dotenv

# TypedDict   -> Defines the structure/schema of our output
# Annotated   -> Adds descriptions to fields for the LLM
# Optional    -> Value can be list[str] OR None
from typing import TypedDict, Annotated, Optional


# ------------------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# ------------------------------------------------------------

# Loads variables from the .env file
load_dotenv()


# ------------------------------------------------------------
# 2. CREATE THE LLM
# ------------------------------------------------------------

model = ChatGroq(

    # Model that Groq will use
    model="openai/gpt-oss-20b",

    # Controls randomness/creativity
    # Lower = more predictable
    # Higher = more creative
    temperature=0.7
)


# ------------------------------------------------------------
# 3. DEFINE OUTPUT SCHEMA
# ------------------------------------------------------------

# TypedDict tells the LLM what structure we want in the output.
#
# Expected structure:
#
# {
#     "key_themes": [...],
#     "summary": "...",
#     "sentiment": "...",
#     "pros": [...],
#     "cons": [...]
# }

class Review(TypedDict):

    # list[str] means:
    # We expect a LIST containing STRING values.
    #
    # Annotated adds a description explaining what the field means.
    key_themes: Annotated[
        list[str],
        "A list of key themes or topics mentioned in the review"
    ]

    # A string containing a short summary
    summary: Annotated[
        str,
        "A brief summary of the review"
    ]

    # A string representing the overall sentiment
    sentiment: Annotated[
        str,
        "The sentiment of the review (positive, negative, or neutral)"
    ]

    # Optional[list[str]] means the VALUE can be:
    # ["good camera", "fast charging"]
    # OR
    # None
    pros: Annotated[
        Optional[list[str]],
        "A list of positive aspects or advantages mentioned in the review"
    ]

    cons: Annotated[
        Optional[list[str]],
        "A list of negative aspects or disadvantages mentioned in the review"
    ]


# ------------------------------------------------------------
# 4. CREATE STRUCTURED MODEL
# ------------------------------------------------------------

# Normal model:
#
# model.invoke(...)
#       ↓
# AIMessage / normal text response
#
#
# Structured model:
#
# structured_model.invoke(...)
#       ↓
# Python dictionary following our Review schema

structured_model = model.with_structured_output(Review)


# ------------------------------------------------------------
# 5. GIVE INPUT TO THE MODEL
# ------------------------------------------------------------

result = structured_model.invoke(
"""
I have been using the Xiaomi 14 for about three months, and my
experience has been mostly positive, although there are several
things that could be improved.

The phone performs extremely well in everyday use. Apps open quickly,
multitasking is smooth, and even demanding games run without noticeable
lag. The AMOLED display is bright, sharp, and has excellent colors.
Battery life easily lasts me an entire day, and the fast charging is
one of my favorite features because I can charge the phone significantly
in just a few minutes.

The camera performs very well during the daytime and produces detailed
photos with good colors. However, low-light photography is inconsistent,
and sometimes images look overly processed.

While the hardware feels premium, the software experience is not as
polished. There are several pre-installed applications that I don't use,
and I occasionally receive unnecessary recommendations and notifications.
I also noticed a few minor bugs after a recent software update.

Compared with similarly priced Samsung and Apple phones, Xiaomi provides
excellent hardware for the money. However, Samsung and Apple still offer
a more refined software experience, longer and more reliable software
support, and a stronger ecosystem.

Overall, I am satisfied with the phone because performance, display,
battery life, and charging speed are more important to me than the
software issues. I would recommend it to someone looking for strong
hardware and good value, but users who prioritize clean software and
long-term support may prefer other brands.
"""
)


# ------------------------------------------------------------
# 6. PRINT STRUCTURED OUTPUT
# ------------------------------------------------------------

print(result)


# Since result is dictionary-like, we can access individual fields:

# print(result["summary"])
# print(result["sentiment"])
# print(result["key_themes"])
# print(result["pros"])
# print(result["cons"])