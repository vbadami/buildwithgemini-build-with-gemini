# My agent: California State Parks Camping Assistant
One-liner: A conversational agent that helps outdoor enthusiasts find and compare available campsites for specific date ranges across California State Parks.

Tool coverage:
- Memory: User camping preferences (tent vs. RV, dog-friendly, hookups required, preferred regions/parks like Big Sur, Tahoe, or Santa Cruz)
- Tools: Search campsite availability by park & date range, fetch park amenities & rules
- Catalog/UI: Collection of matching campsites rendered as interactive cards & comparison tables (site #, nightly price, max capacity, amenities)
- Image gen: Scenic visual previews for park environments and campsite settings
- Sandbox: Total trip cost computation (nightly rate * nights + reservation fees + vehicle entry fees)

Core rails (everyone): memory, tools, eval, deploy, frontend
My stretch menu (pick later): A2UI cards/tables catalog, scenic image generation, sandbox cost calculator
First eval question: "Find available dog-friendly tent campsites in or near Big Sur for 2 nights next month under $60/night."
