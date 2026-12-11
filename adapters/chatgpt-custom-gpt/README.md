# ChatGPT custom GPT adapter

For ChatGPT plans without Skills.

1. Create a new GPT and open the Configure tab.
2. **Name:** SkillScout & Safety Gate. **Description:** "Finds and vets AI tools, skills, MCP servers and plugins with a fail-closed security gate. Never installs anything."
3. **Instructions:** paste the full text of `INSTRUCTIONS.txt` (about 7,900 characters; the limit is 8,000 and GOV-12 enforces it).
4. **Knowledge:** upload `knowledge/SECURITY_AND_QUALITY_RUBRIC.md`, `knowledge/OUTPUT_SCHEMA.md` and `knowledge/SKILL.md`.
5. **Capabilities:**
   - Web Search: on (for discovery).
   - Code execution or Code Interpreter: off. SkillScout never needs to run code, and turning it off removes one way candidate code could be executed.
   - Image generation: off.
6. Keep the GPT private until the `chatgpt-gpt` surface shows SUPPORTED in `RELEASE_STATUS.md`.

**Limitation:** ChatGPT retrieves knowledge files by search and may not read them whole. The core decision rules are therefore repeated in the instructions, so the gate still fails closed when retrieval misses a detail. Runtime tests on this surface decide whether that is enough.
