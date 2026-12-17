# Define the input schema
from pydantic import BaseModel, Field

class PriceInput(BaseModel):

    price: float = Field(
        gt=0,
        description="Price of a single product in rupees"
    )

    quantity: int = Field(
        ge=1,
        description="Number of products purchased"
    )


# Create the normal Python function

def calculate_price(price: float, quantity: int) -> float:

    # Calculate total cost of all products
    return price * quantity



# Convert the function into a StructuredTool
from langchain_core.tools import StructuredTool

price_tool = StructuredTool.from_function(

    # Actual Python function to execute
    func=calculate_price,

    # Name exposed to the LLM
    name="calculate_price",

    # Helps the LLM decide when to use this tool
    description="Calculate total purchase price of products",

    # Pydantic schema for input validation
    args_schema=PriceInput
)




# Manually execute the tool
result = price_tool.invoke({
    "price": 500,
    "quantity": 3
})

print(result)