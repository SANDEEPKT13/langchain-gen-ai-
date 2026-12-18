from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from typing import Type


# Define and validate the expected tool arguments
class PriceInput(BaseModel):

    price: float = Field(
        gt=0,
        description="Price of one product"
    )

    quantity: int = Field(
        ge=1,
        description="Number of products"
    )

class PriceTool(BaseTool):

    # Name exposed to the LLM
    name: str = "calculate_price"

    # Helps the LLM understand when to use this tool
    description: str = "Calculate the total price of products"

    # Pydantic schema for input validation
    args_schema: Type[BaseModel] = PriceInput

    # Actual business logic of the tool
    def _run(self, price: float, quantity: int) -> float:

        return price * quantity



price_tool = PriceTool()


result = price_tool.invoke({
    "price": 800,
    "quantity": 5
})

print(result)