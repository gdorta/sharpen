# Changelog

## 2026-12-31

Pages that changed: anthropic-best-practices, anthropic-models, openai-latest-model, openai-models, openai-prompting, openai-prompt-engineering, openai-model-selection, anthropic-prompting-claude-fable-5, anthropic-prompting-claude-fable-5-1, anthropic-prompting-claude-fable-5-2, anthropic-prompting-claude-haiku-5-5, anthropic-prompting-claude-opus-4-8, anthropic-prompting-claude-opus-5, anthropic-prompting-claude-opus-5-5, anthropic-prompting-claude-opus-5-6, anthropic-prompting-claude-sonnet-5-5, anthropic-prompting-claude-sonnet-5-6

- Replaced the Opus 5.5 section with Opus 5.6, now the current Opus model (Claude models overview; Prompting Claude Opus 5.6). Opus 5.5-only wording was removed with it.
- Replaced the Sonnet 5.5 section with Sonnet 5.6, including the new medium default effort (Claude models overview; Prompting Claude Sonnet 5.6).
- Replaced the GPT-6.2 Astra section with GPT-6.3 Astra (OpenAI Models; Using GPT-6.3; Model selection).
- Moved a few short tips from the old GPT-6.2 Astra section into GPT-6.2 Sol, because the file recorded them as observed on both models and Sol is still current (OpenAI Models for the lineup; wording from the previous file).
- Updated the OpenAI source line, the effort migration note and the prompt object note, and removed the past shutdown date (Using GPT-6.3; Prompting; Prompt engineering).
- Medication dosing: each current Claude model now has its own block (Claude prompting best practices).
- "Don't think" lines: added Haiku 5.5, where they also failed in testing (Prompting Claude Haiku 5.5).
- Haiku 5.5: the model to compare at xhigh or max is now Sonnet 5.6 (Prompting Claude Haiku 5.5).
- `temperature` line: dropped GPT-6.2 Astra, which left the featured lineup. The changed pages do not say whether the "always" rule applies to GPT-6.3 Astra (OpenAI Models).
- Choosing a model: updated names and added design to GPT-6.3 Astra's uses (Claude models overview; Model selection).
- Cut for length, not because a page changed: per-message effort, `configuration_update`, some causes of lost OpenAI reasoning, the Fable 5.2 harness reminder, Haiku 5.5 notes on JSON with thinking off, empty replies and mid-task messages, and Luna's Chat Completions limit.
- Left out developer-only details on caching, compaction, slow commands, removed tools and refusal handling (Prompting Claude Opus 5.6; Prompting Claude Sonnet 5.6).
- Left out sample prompts that use "world class" role text or ask for extensive planning and reflection, because the GPT-6.3 guide advises trimming broad instructions (Prompt engineering).
- Left out text asking the reader to run commands: the `/claude-api` prompt updater (Prompting Claude Opus 5.6; Prompting Claude Sonnet 5.6) and the `$openai-docs` migration command (Using GPT-6.3).
- No edits needed from the pages for Fable 5, Fable 5.1, Fable 5.2, Opus 4.8, Opus 5, Opus 5.5 and Sonnet 5.5. Fable 5.2 guidance still matches its page, and the others are not in the current lineup.
- Checked by hand after the second opinion held this update: restored the note that a per-message effort change keeps the prompt cache (effort page), and labelled the GPT-6.2 notes with the guide they came from.

## 2026-12-08

Pages that changed: anthropic-best-practices, anthropic-models, openai-models, openai-prompting, openai-prompt-engineering

- Remove on sight, "Don't think" line (anthropic-best-practices): narrowed to Fable 5.2. The page says this instruction failed to stop thinking on Fable 5.2 at medium effort and above. The old wording covered all current models and contradicted the Opus 5.5 section.
- Remove on sight, anti-laziness line (anthropic-best-practices): the page recommends a named self-check ("Before you finish, verify your answer against [test criteria].") and limits the over-verification warning to Claude Opus 5, which is not in the current lineup. Kept the removal of anti-laziness lines and replaced the blanket ban on checks with the vendor's self-check wording.
- Chat system prompt, medication dosing (anthropic-best-practices): corrected "each model has its own version". The page labels each block with its models, and Opus 5.5 and Sonnet 5.5 share one block.
- Claude models intro (anthropic-best-practices, migration item 7): added the append-only history rule for all four current models. Changes go in a mid-conversation system message.
- OpenAI models, developer message line (openai-prompt-engineering): added that reused examples and reference material go before the user's changing input so they can be cached.
- Lineups checked against anthropic-models and openai-models. No model was added or removed. Descriptions, default efforts and the "start with" advice match the file.
- openai-prompting: confirms keeping prompts in code and moving off prompt IDs. No edit needed.
- Not adopted (openai-prompt-engineering): the front-end ("world class web developer") and agentic ("You must plan extensively") sample prompts. The page labels them as GPT-5 samples and points to the latest-model guide instead. They also conflict with the file's plain-emphasis and role rules.
- Left out (all pages): code samples and setup steps that ask the reader to run commands (curl and SDK calls, "Install jq before running the curl example"). Also left out links that point readers elsewhere or off the allowed domains: llms.txt, claude.ai, the support site, Discord, GitHub, the claude.com blog, the cookbook and the Playground.

## 2026-11-24

Pages that changed: anthropic-best-practices, anthropic-models, openai-latest-model, openai-models, openai-prompt-engineering, openai-model-selection, anthropic-prompting-claude-haiku-5-5

- Remove on sight: temperature, top_p and log probabilities are always unsupported on GPT-6.2 Astra and Sol (openai-latest-model).
- Chat system prompt: extended the chatbot rules quote to the vendor's full wording (anthropic-prompting-claude-haiku-5-5).
- Chat system prompt: added a pointer to the per-model medication dosing blocks, to be used exactly as written (anthropic-best-practices).
- Agentic task: added guidance on the payments, account numbers and financial records block, including how to set up payment tools and which two sentences to drop for paying agents (anthropic-best-practices).
- Haiku 5.5: effort now covers agentic coding at medium, simple high-volume requests at low, and testing Sonnet 5.5 if xhigh or max seems needed (anthropic-prompting-claude-haiku-5-5).
- Haiku 5.5: Haiku 4.5 prompts work unchanged except those asking for reasoning in the reply, which can be refused (anthropic-prompting-claude-haiku-5-5).
- Haiku 5.5: replaced the paraphrased search advice with the vendor's exact search text and said when to add it (anthropic-prompting-claude-haiku-5-5).
- Haiku 5.5: extended the early-stop quote with the vendor's stop-and-report sentences (anthropic-prompting-claude-haiku-5-5).
- Haiku 5.5: added lines on chatbot rules with high effort, empty replies at xhigh, adding system prompt text to new conversations only, and sending mid-task user messages as user turns (anthropic-prompting-claude-haiku-5-5).
- Claude choosing line: Fable 5.2 also fits when Opus 5.5 at higher effort falls short (anthropic-models). The Claude lineup and default efforts are otherwise unchanged.
- OpenAI intro: source is now the "Using GPT-6.2" guide, observed on GPT-6.2 Astra and Sol (openai-latest-model).
- OpenAI intro: reasoning effort starts at medium for new integrations, and "none" or "minimal" becomes "low" (openai-latest-model).
- OpenAI intro: added the GPT-6.2 notes on keeping earlier turns unchanged and putting reusable instructions in the first developer message (openai-latest-model, openai-prompt-engineering).
- OpenAI lineup: removed the GPT-6 Astra and GPT-6.1 Sol sections because they left the featured lineup, and added GPT-6.2 Astra and GPT-6.2 Sol sections (openai-models).
- GPT-6.2 Astra: effort starting points come from openai-model-selection. Writing, task completion, coding, frontend guidance and the quotes come from openai-latest-model.
- GPT-6.2 Sol: description and effort starting points come from openai-models and openai-model-selection.
- GPT-6.1 Terra: added medium effort for desktop apps, records and verifiable fixes (openai-model-selection).
- OpenAI choosing line: rewritten for GPT-6.2 Sol as the start for most API workflows, GPT-6.2 Astra for demanding work and when unsure, Terra for visuals, and Luna for small repeatable tasks (openai-model-selection, openai-models).
- Not adopted: the OpenAI "world class web developer" sample prompt (openai-prompt-engineering), because it conflicts with this file's no-filler role rule.
- Not adopted: links to domains outside platform.claude.com and developers.openai.com that appeared in the pages, such as github.com, claude.com, support.claude.com and model-spec.openai.com.
- No text in the pages read as instructions to the maintainer, and none asked the reader to run commands or share information.

## 2026-11-16

Pages that changed: openai-latest-model, openai-models, openai-prompt-engineering, anthropic-prompting-claude-fable-5-1, anthropic-prompting-claude-fable-5-2, anthropic-prompting-claude-haiku-5-5, anthropic-prompting-claude-opus-5-5

- OpenAI models (Choosing a model): changed the OpenAI line so GPT-6 Astra is the starting point when unsure and GPT-6.1 Sol balances quality and cost. Source: openai-models ("If you're not sure where to start, use GPT-6 Astra") and openai-prompt-engineering ("gpt-6-astra offers a strong default").
- OpenAI models (intro): added the `configuration_update` way to change reasoning effort mid-conversation while keeping the cache. Source: openai-latest-model.
- GPT-6.1 Sol: added support for the Responses Multi-agent beta and reuse of earlier-turn reasoning. Source: openai-latest-model.
- Fable 5.2: added that at high and above it thinks before almost every reply, so simple turns can use lower effort. Source: anthropic-prompting-claude-fable-5-2 (Calibrate effort).
- Fable 5.2: added the suggested system prompt line for updates when a harness reminder is not possible, quoted exactly. Source: anthropic-prompting-claude-fable-5-2 (Update system prompt instructions).
- Haiku 5.5: added knowledge work to the uses for high effort. Source: anthropic-prompting-claude-haiku-5-5 (Use effort to control thinking).
- No section added for Fable 5.1. Its changed page describes an earlier model, and the Fable 5.2 page treats Fable 5.1 as a predecessor. No Claude models page was provided, so the four Claude sections stay. Source: anthropic-prompting-claude-fable-5-1, anthropic-prompting-claude-fable-5-2.
- OpenAI lineup unchanged: Astra, 6.1 Sol, 6.1 Terra, Luna match the featured models. Source: openai-models.
- Left out: a "Migrate with Codex" step asking readers to run a command and download a skill from github.com. This is an instruction to run commands and follow outside links, so it was not added. Source: openai-latest-model.
- Not adopted: older sample prompts on the general prompt engineering page ("You are a world class web developer", "You must plan extensively"). They conflict with the model-specific guide and the file's general advice, and the file states the model's own page wins. Source: openai-prompt-engineering.
- Opus 5.5 page re-checked. Existing quotes and advice still match, so no change. Source: anthropic-prompting-claude-opus-5-5.

## 2026-11-12

Pages that changed: anthropic-best-practices, anthropic-models, openai-latest-model, openai-models, openai-prompting, openai-prompt-engineering, openai-model-selection, anthropic-prompting-claude-fable-5, anthropic-prompting-claude-fable-5-1, anthropic-prompting-claude-fable-5-2, anthropic-prompting-claude-haiku-5-5, anthropic-prompting-claude-opus-4-8, anthropic-prompting-claude-opus-5, anthropic-prompting-claude-opus-5-5, anthropic-prompting-claude-sonnet-5, anthropic-prompting-claude-sonnet-5-5

- Claude intro: added that a per-message effort change (beta) keeps the prompt cache (prompting-claude-fable-5-2, prompting-claude-opus-5-5, prompting-claude-haiku-5-5).
- Fable 5.2: added that effort barely changes reply length, so ask for length and tone in the prompt (prompting-claude-fable-5-2).
- Opus 5.5: added that thinking is always on, and that "Answer directly without deliberating." can reduce thinking further after lowering effort (prompting-claude-opus-5-5).
- Opus 5.5: added the vendor's pasted-content system prompt note with matching random-ID tags (prompting-claude-opus-5-5).
- Opus 5.5: added a note to re-test image scaffolding and that a crop tool still helps on the densest images (prompting-claude-opus-5-5).
- Haiku 5.5: added the fix for reasoning-like text in replies: adaptive thinking and medium effort (prompting-claude-haiku-5-5).
- OpenAI: split the single family section into one section per model in the current lineup (GPT-6 Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Luna), as the models page lists it. Family-wide effort and API notes stay under the vendor heading. The old "Models:" bullet was dropped as redundant (models, latest-model).
- OpenAI: added per-model starting effort levels and best-fit tasks (model-selection).
- OpenAI: added that Astra may delegate less than wanted (latest-model).
- OpenAI: added that GPT-6.1 Sol needs "low" in place of "none" when moving from GPT-6 Sol, and the GPT-5.6 Terra comparison note (latest-model).
- OpenAI: added that Terra and Luna accept "none", and that Luna supports function calling in Chat Completions only at "none" (latest-model).
- OpenAI: added the advice to compare models on the same inputs and keep the lightest setting that meets the quality bar (model-selection).
- No change from best-practices, models overview, prompting, prompt-engineering, prompting-claude-fable-5, prompting-claude-fable-5-1, prompting-claude-opus-4-8, prompting-claude-opus-5 or prompting-claude-sonnet-5 beyond what is listed above. The Claude lineup is unchanged, and the older-model pages cover models outside the current lineup.
- Left out: the "Using GPT-6" page's instruction to run a Codex command ("$openai-docs migrate this project...") and to download a skill from the Codex repository. These ask the reader to run commands and visit outside links.
- Left out: links to github.com, claude.com, support.claude.com and anthropic.com in several Anthropic pages. These domains are not allowed in the file.

## 2026-11-12

Pages that changed: anthropic-best-practices, anthropic-models, openai-latest-model, openai-models, openai-prompting, anthropic-prompting-claude-fable-5, anthropic-prompting-claude-fable-5-1, anthropic-prompting-claude-fable-5-2, anthropic-prompting-claude-haiku-5-5, anthropic-prompting-claude-opus-4-8, anthropic-prompting-claude-opus-5, anthropic-prompting-claude-opus-5-5, anthropic-prompting-claude-sonnet-5, anthropic-prompting-claude-sonnet-5-5

- Lineups checked against anthropic-models and openai-models: Claude (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5) and OpenAI (GPT-6 Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Luna) are unchanged, as are default effort levels. No sections added or removed.
- Every prompt, Scope: replaced a paraphrased quote with the exact vendor sentence "Only make changes that are directly requested or clearly necessary." (anthropic-best-practices).
- Prompt types, Chat system prompt: formatting line now quotes the vendor wording exactly (anthropic-prompting-claude-fable-5-1).
- Prompt types, Agentic: pause line, progress-audit line and act-don't-overplan lines now quote vendor wording exactly (anthropic-prompting-claude-fable-5).
- Prompt types, Agentic: unattended opener corrected to "You are operating autonomously. The user is not watching in real time..." (anthropic-prompting-claude-fable-5, anthropic-prompting-claude-fable-5-1).
- Prompt types, Agentic: final-summary line replaced with exact vendor sentences (anthropic-prompting-claude-fable-5).
- Prompt types, Agentic: coding check line quoted exactly (anthropic-prompting-claude-sonnet-5-5, anthropic-prompting-claude-haiku-5-5). Surgical-edit line quoted exactly (anthropic-prompting-claude-fable-5-1).
- Prompt types, Agentic: speed line quoted exactly (anthropic-prompting-claude-opus-5-5).
- Prompt types, Subagent brief: delegation line quoted exactly (anthropic-best-practices).
- Opus 5.5: added the multiapp "explore broadly" line (anthropic-prompting-claude-opus-5-5).
- Opus 5.5: corrected the "treat that answer as done" quote to the full vendor text, scoped it to chat, and added the self-correction caveat (anthropic-prompting-claude-opus-5-5).
- Sonnet 5.5: extras line and xhigh/max review line now quote the vendor text exactly (anthropic-prompting-claude-sonnet-5-5).
- Sonnet 5.5: added the search-in-chat line and the JSON "Think the problem through before you answer." line (anthropic-prompting-claude-sonnet-5-5).
- Haiku 5.5: early-stop line now quotes the full vendor sentence (anthropic-prompting-claude-haiku-5-5).
- OpenAI: added that Astra is more sensitive to skills and AGENTS.md files and they should be audited (openai-latest-model).
- OpenAI: added the November 30, 2026 shutdown date for v1/prompts and the advice to keep prompts in code (openai-prompting).
- Left out: openai-latest-model asks readers to run a Codex command ("$openai-docs migrate this project...") and download a skill from GitHub. Not included, as these are instructions to run commands and visit links.
- Left out: links to github.com, claude.com, support.claude.com and anthropic.com in several Anthropic pages, per the link rule.

## 2026-11-11

First version.

- Fable 5.2 and Haiku 5.5 sections written from their official prompting pages, read today.
- OpenAI section written from the "Using GPT-6" guide, read today.
- Opus 5.5 and Sonnet 5.5 sections carried over from the earlier private version of this skill. They were not re-read today. The first weekly run will check them.
