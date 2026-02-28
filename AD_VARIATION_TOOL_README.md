# AI Ad Variation Generator

This tool helps create multiple variations of advertisements using AI. It leverages the OpenAI API to generate different versions of ad copy based on a product description.

## Features

- Generate multiple ad variations from a single product description
- Customize the tone of the ads (professional, casual, humorous, etc.)
- Specify the number of variations to generate
- Each variation includes a headline, description, and call-to-action

## Requirements

- Python 3.7+
- OpenAI API key

## Setup

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

3. Add your OpenAI API key to the `.env` file:
   ```bash
   OPENAI_API_KEY=your_actual_api_key_here
   ```

## Usage

Run the script:
```bash
python ad_variation_tool.py
```

Follow the prompts to enter:
- Product or service description
- Number of variations to generate
- Desired tone for the ads

## Example

```
AI Ad Variation Generator
==============================
Enter the product or service description: Premium coffee beans sourced from Colombia
How many variations would you like? (default 5): 3
What tone would you like? (professional, casual, humorous, etc.) [default: professional]: casual

Generating ad variations...

Generated 3 ad variations:

Variation 1:
  Headline: Wake Up to Colombian Excellence
  Description: Discover the rich, full-bodied flavor of our premium coffee beans, straight from the mountains of Colombia to your cup.
  Call to Action: Order now and taste the difference!
--------------------------------------------------
Variation 2:
  Headline: Morning Magic in Every Cup
  Description: Start your day right with our carefully selected Colombian coffee beans, roasted to perfection for that perfect morning brew.
  Call to Action: Shop today and elevate your coffee game!
--------------------------------------------------
Variation 3:
  Headline: From Colombia to Your Kitchen
  Description: Experience authentic Colombian coffee culture with our premium beans that deliver smooth, complex flavors in every sip.
  Call to Action: Get yours now and enjoy café-quality coffee at home!
--------------------------------------------------
```

## Customization

You can modify the `generate_ad_variations` function in `ad_variation_tool.py` to:
- Adjust the AI model used (currently gpt-3.5-turbo)
- Change the temperature setting for more or less creativity
- Modify the prompt to get different ad formats
- Adjust the number of tokens allowed for longer or shorter responses

## License

This project is open source and available under the MIT License.