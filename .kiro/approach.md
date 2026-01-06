## Solution Approach

This project implements a "Referee" system instead of a traditional chatbot.

Rather than returning one answer, the tool:
- Compares multiple AI APIs side-by-side
- Explains pros and cons for each option
- Highlights key trade-offs
- Provides a contextual recommendation with reasoning

The system uses a live Gemini model to dynamically analyze user constraints
and generate structured comparisons in JSON format. When live model access
is unavailable, the system falls back to a deterministic referee logic to
ensure reliability.

This approach helps users choose the best option rather than simply consume output.
