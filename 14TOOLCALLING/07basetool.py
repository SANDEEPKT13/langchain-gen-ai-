# def calculate_price(price: float, quantity: int):
#     return price * quantity


# price_tool = StructuredTool.from_function(
#     func=calculate_price,
#     name="calculate_price",
#     description="Calculate total price",
#     args_schema=PriceInput
# )



# Here, our function and tool definition are separate.

# With BaseTool, we can combine everything inside a single class.

class PriceTool(BaseTool):

    name: str = "calculate_price"

    description: str = "Calculate total price"

    args_schema: Type[BaseModel] = PriceInput

    def _run(self, price: float, quantity: int):       #this method is meant for internal use inside this class, not to be called directly from outside
        return price * quantity


    # This becomes particularly useful when tools have complex business logic, database connections, API clients, configuration or multiple internal methods.