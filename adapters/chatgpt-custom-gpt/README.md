# ChatGPT Custom GPT adapter

For ChatGPT configurations that use a Custom GPT rather than the Skills feature.

1. Create a new GPT and open its configuration.
2. Name: SkillScout & Safety Gate.
3. Description: Finds and evaluates AI tools, skills, MCP servers and plugins through a security-first gate. Does not install or connect candidates.
4. Paste INSTRUCTIONS.txt into the Instructions field.
5. Upload the required knowledge files from the adapter package.
6. Keep code execution disabled. Enable only the retrieval capability needed for discovery, if available.
7. Keep the GPT private until chatgpt-gpt is SUPPORTED in RELEASE_STATUS.md.

**Limitation:** Knowledge retrieval may be partial. Runtime testing is required to verify that the complete rulebook and output schema are applied. Do not infer support from successful file upload.
