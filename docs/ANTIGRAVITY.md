# Antigravity Skill

Install this repository as a Skill by giving Antigravity the repository URL:

`https://github.com/muhmmadabdullah1/ai-film-studio`

The skill entry point is the root `SKILL.md`. Once installed, ask naturally, for example:

- "Research and make a 3-minute original ocean-monster suspense film."
- "Continue the current film project and generate the remaining shots."
- "Review the final cut, prepare YouTube metadata, and upload it privately."

The agent should use the repository as its working skill package and create a separate project workspace for each film. It should not ask the user to run shell commands unless the Antigravity environment cannot execute them itself.

## What is required for a complete film

- An LLM/research-capable agent for development and planning.
- A configured video/image generation provider and a TTS provider for actual generated media. Provider API access and billing are separate from this repository.
- FFmpeg for local final assembly. CPU rendering is supported; a dedicated GPU is not required.
- Google OAuth Desktop credentials and one-time channel authorization for YouTube upload.

This skill does not pretend that provider websites can be automated without an authorized API or supported integration. When a provider is missing, complete the creative package and identify the exact blocker.
