# PDF MASTERS — starter project

A starter codebase for a PDF utility website and a ChatGPT-compatible MCP server.

## Included
- Responsive blue/white website interface
- Pricing display: Free, ₹199/month, ₹499/year
- FastAPI backend with PDF merge, split, and text extraction endpoints
- MCP server scaffold exposing PDF tools
- Setup notes for deployment

## Important
This is a development starter, not a deployed service. Before public launch:
1. Install dependencies and test all PDF operations.
2. Add authentication and subscription enforcement.
3. Configure a payment provider (for example Razorpay) using your own merchant account.
4. Deploy the API with HTTPS and configure CORS.
5. Publish the MCP server at a stable HTTPS endpoint, then register that endpoint in your ChatGPT app/plugin configuration.
6. Configure domain, hosting, privacy policy, terms, and support contact.

Do not put API keys or payment secrets in frontend code.
