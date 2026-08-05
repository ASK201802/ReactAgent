from langchain_core.tools import tool
from data.products_data import prices, discount_codes

@tool
def get_products_price(product: str) -> float:
    """
    Get the price of a product.
    
    Args:
        product (str): The name of the product.
    
    Returns:
        float: The price of the product.
    """
    # This is a placeholder implementation
    # In a real scenario, this would query a database or API
    return prices.get(product.lower(), 0.0)

@tool
def get_products_price_with_discount(product: str, discount_code: str) -> float:
    """
    Get the price of a product with a discount code.
    
    Args:
        product (str): The name of the product.
        discount_code (str): The discount code.
    
    Returns:
        float: The price of the product with the discount code.
    """
    # This is a placeholder implementation
    # In a real scenario, this would query a database or API
    return prices.get(product.lower(), 0.0) * (1 - discount_codes.get(discount_code.upper(), 0.0))
