import os
import openai
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_ad_variations(product_description, num_variations=5, tone="professional"):
    """
    Generate ad variations based on a product description
    
    Args:
        product_description (str): Description of the product or service
        num_variations (int): Number of variations to generate (default 5)
        tone (str): Tone of the ads (professional, casual, humorous, etc.)
    
    Returns:
        list: List of generated ad variations
    """
    prompt = f"""
    Create {num_variations} different ad variations for the following product/service:
    
    Product/Service: {product_description}
    
    Tone: {tone}
    
    Each variation should include:
    - A catchy headline
    - A short description
    - A call-to-action
    
    Format each variation as JSON with keys: "headline", "description", "call_to_action"
    Return only the JSON array with no other text.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert copywriter specializing in creating compelling advertisements."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        
        # Extract the content from the response
        content = response.choices[0].message.content.strip()
        
        # Remove any markdown formatting if present
        if content.startswith("```json"):
            content = content[7:]  # Remove ```json
        if content.endswith("```"):
            content = content[:-3]  # Remove ```
            
        # Parse the JSON response
        variations = json.loads(content)
        
        return variations
        
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON response: {e}")
        print(f"Raw response: {content}")
        return []
    except Exception as e:
        print(f"Error generating ad variations: {e}")
        return []

def main():
    print("AI Ad Variation Generator")
    print("=" * 30)
    
    # Get product description from user
    product_description = input("Enter the product or service description: ")
    
    # Get number of variations
    try:
        num_variations = int(input("How many variations would you like? (default 5): ") or "5")
    except ValueError:
        num_variations = 5
    
    # Get desired tone
    tone = input("What tone would you like? (professional, casual, humorous, etc.) [default: professional]: ") or "professional"
    
    print("\nGenerating ad variations...")
    variations = generate_ad_variations(product_description, num_variations, tone)
    
    if variations:
        print(f"\nGenerated {len(variations)} ad variations:\n")
        for i, variation in enumerate(variations, 1):
            print(f"Variation {i}:")
            print(f"  Headline: {variation.get('headline', 'N/A')}")
            print(f"  Description: {variation.get('description', 'N/A')}")
            print(f"  Call to Action: {variation.get('call_to_action', 'N/A')}")
            print("-" * 50)
    else:
        print("No variations were generated. Check your API key and connection.")

if __name__ == "__main__":
    main()