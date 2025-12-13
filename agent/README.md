# AI Agent for Healthcare Content Analysis

A Python application that fetches web content and uses AI (DSPy) to extract demographic information, medications, and adverse events from healthcare-related text. This tool is particularly useful for pharmacovigilance, patient forum analysis, and healthcare content monitoring.

## Application Workflow

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                           AI Agent for Healthcare Content Analysis            │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────┐    1. Read URLs    ┌──────────────┐    2. Process URLs    ┌──────────────┐
│   URLs.txt  │ ───────────────────►│   main.py    │ ─────────────────────►│   Async      │
│             │                   │              │                     │   Processing │
│ - URL1      │                   │              │                     │              │
│ - URL2      │                   │              │                     │              │
│ - URL3      │                   │              │                     │              │
└─────────────┘                   └──────────────┘                     └─────┬────────┘
                                                                            │
                                                                            │ 3. For each URL
                                                                            │
         ┌────────────────────────────────────────────────────────────────▼────────────────┐
         │                         WebContentFetcher                                       │
         │                                                                               │
         │  ┌─────────────┐    4a. Check Cache    ┌────────────┐    4b. If not cached   │
         │  │   Cache     │ ◄─────────────────── │   URL      │ ──────────────────────►│
         │  │             │                      │            │                       │
         │  │ [URL].json  │                      │  www.site  │                       │
         │  │ TTL: 24h    │                      │  .com      │                       │
         │  └─────────────┘                      └────────────┘                       │
         │         ▲                                                                   │
         │         │ 5. Store in Cache                                                   │
         │         │                                                                   │
         │  ┌───────┴───────┐                                                           │
         │  │   Content     │ ────────────────────────────────────────────────────────┘
         │  │   Parser      │
         │  │               │    6. Parse HTML & Extract Readable Content
         │  │ readability   │
         │  │   lib         │
         │  └───────────────┘
         │         │
         │         ▼
         │  ┌───────────────┐
         │  │   Clean Text  │
         │  │   Content     │
         │  └───────────────┘
         └─────────────────────────────────────────────────────────────────────────────┘
                                                                 │
                                                                 │ 7. Send to AI
                                                                 ▼
         ┌─────────────────────────────────────────────────────────────────────────────┐
         │                          DSPy AI Agent                                       │
         │                                                                               │
         │  ┌─────────────────────────────────────────────────────────────────────┐    │
         │  │           DemographicMedicationAndAdverseEventsPredictor             │    │
         │  │                                                                     │    │
         │  │  ┌──────────────┐    8. Analyze Content    ┌─────────────────┐     │    │
         │  │  │   Chain of   │ ──────────────────────►│  LLM API Call   │     │    │
         │  │  │   Thought    │                       │  (GPT/Claude)    │     │    │
         │  │  │              │                       │                 │     │    │
         │  │  └──────────────┘                       └─────────────────┘     │    │
         │  │         │                                           │             │    │
         │  │         ▼                                           ▼             │    │
         │  │  ┌─────────────────┐    9. Extract Information   ┌────────────┐    │    │
         │  │  │  Prediction     │ ◄───────────────────────── │   JSON     │    │    │
         │  │  │  Engine         │                           │   Output   │    │    │
         │  │  │                 │                           │            │    │    │
         │  │  │ • Age Groups    │                           │ persons: [│    │    │
         │  │  │ • Gender        │                           │   {        │    │    │
         │  │  │ • Medications   │                           │     age_   │    │    │
         │  │  │ • Adverse       │                           │     group, │    │    │
         │  │  │   Events        │                           │     gender│    │    │
         │  │  │ • Confidence    │                           │   }       │    │    │
         │  │  │ • Evidence      │                           │ ]          │    │    │
         │  │  └─────────────────┘                           └────────────┘    │    │
         │  └─────────────────────────────────────────────────────────────────────┘    │
         └─────────────────────────────────────────────────────────────────────────────┘
                                                                 │
                                                                 │ 10. Display Results
                                                                 ▼
         ┌─────────────────────────────────────────────────────────────────────────────┐
         │                           Output Display                                      │
         │                                                                               │
         │  ┌─────────────────────────────────────────────────────────────────────┐    │
         │  │                           Person 1                                   │    │
         │  │                                                                     │    │
         │  │  Age Group: adult (26-45)                                          │    │
         │  │  Gender: male                                                      │    │
         │  │  Medications:                                                      │    │
         │  │    • Sertraline - 50mg                                            │    │
         │  │    • Ibuprofen - 400mg as needed                                  │    │
         │  │  Adverse Events:                                                   │    │
         │  │    • Nausea (related to: Sertraline)                              │    │
         │  │    • Drowsiness                                                   │    │
         │  │    • Dry mouth                                                    │    │
         │  │  Confidence: high                                                  │    │
         │  │  Evidence: "Started experiencing nausea after beginning..."       │    │
         │  └─────────────────────────────────────────────────────────────────────┘    │
         │                                                                               │
         │  ┌─────────────────────────────────────────────────────────────────────┐    │
         │  │                           Person 2                                   │    │
         │  │  ...                                                                 │    │
         │  └─────────────────────────────────────────────────────────────────────┘    │
         │                                                                               │
         │  Cache Status: 5 files (2.34 MB)                                            │
         └─────────────────────────────────────────────────────────────────────────────┘
```

## Features

- **Web Content Fetching**: Fetches and parses readable content from web pages using async requests
- **Caching System**: Intelligent caching to avoid re-fetching the same URLs (24-hour TTL)
- **AI-Powered Analysis**: Uses DSPy with LLM to extract:
  - **Demographics**: Age group and gender for persons mentioned
  - **Medications**: Drug names (brand/generic) and dosage information
  - **Adverse Events**: Side effects and adverse reactions

## Installation

1. Install dependencies using uv:
```bash
uv sync
```

2. Set up environment variables for the DSPy agent (optional):
```bash
export LLM_BASE_URL="your-litellm-endpoint"
export LLM_API_KEY="your-api-key"
```

## Usage

### Basic Usage
```bash
# Process URLs from a file
uv run main.py urls.txt

# With custom delay between requests
uv run main.py urls.txt --delay 2

# Clear cache before processing
uv run main.py urls.txt --clear-cache
```

### Command Line Options
- `file_path`: Path to file containing URLs (one per line)
- `--delay`: Delay between requests in seconds (default: 1.0)
- `--timeout`: Request timeout in seconds (default: 30)
- `--summary-only`: Only show summary information (not implemented)
- `--clear-cache`: Clear the content cache before processing

## Input Format

Create a text file with URLs (one per line):
```
https://community.patient.info/t/5-weeks-on-sertraline-advice-wanted/847942
https://example-health-forum.com/discussion/12345
https://health-blog.com/article/side-effects
```

## Output Format

For each URL processed, the tool shows:

### Content Source
- 🗂️ Content from cache (if cached)
- 🌐 Content from web (if freshly fetched)

### AI Analysis Results
```
-------------------- Predicted AD --------------------
Person 1:
  Age Group: adult (26-45)
  Gender: male
  Medications:
    • Sertraline - 50mg
    • Ibuprofen - 400mg as needed
  Adverse Events:
    • Nausea and upset stomach (related to: Sertraline)
    • Drowsiness and fatigue
    • Dry mouth
  Confidence: high
  Evidence: Patient reports experiencing nausea after starting Sertraline 50mg daily, mentions feeling tired and having dry mouth as side effects.

Person 2:
  Age Group: middle_aged (46-65)
  Gender: female
  Medications:
    • Metformin - 1000mg twice daily
    • Lisinopril - 10mg
  Adverse Events:
    • Gastrointestinal issues (related to: Metformin)
    • Persistent cough (related to: Lisinopril)
  Confidence: medium
  Evidence: User discusses Metformin causing stomach problems and mentions cough that started after beginning Lisinopril.
------------------------------------------------------------
```

### Cache Information
At the end, shows cache status:
```
Cache: 5 files (2.34 MB)
```

## Example Results

### Example 1: Mental Health Forum
**URL**: Patient discussing antidepressant experience

**Extracted Information**:
- **Person 1**: Male, adult (26-45)
  - Medications: Sertraline 50mg
  - Adverse Events: Anxiety, insomnia, nausea
  - Evidence: "Started on 50mg Sertraline two weeks ago, experiencing increased anxiety and trouble sleeping"

### Example 2: Diabetes Forum
**URL**: Discussion about medication side effects

**Extracted Information**:
- **Person 1**: Female, middle_aged (46-65)
  - Medications: Metformin 1000mg, Januvia 100mg
  - Adverse Events: Diarrhea, stomach cramps (Metformin)
  - Evidence: "Metformin giving me terrible diarrhea, tried extended release but still having issues"

### Example 3: Multiple Patients
**URL**: Thread with multiple patient experiences

**Extracted Information**:
- **Person 1**: Male, young_adult (18-25)
  - Medications: Adderall XR 30mg
  - Adverse Events: Loss of appetite, anxiety
- **Person 2**: Female, adult (26-45)
  - Medications: Lexapro 10mg
  - Adverse Events: Weight gain, sexual dysfunction

## Architecture

### Components
1. **`main.py`**: Main application with CLI interface
2. **`fetcher.py`**: Web content fetching with caching
3. **`cache.py`**: Content caching system
4. **DSPy Agent**: AI-powered content analysis

### Caching System
- Stores parsed content in `.cache/` directory
- Uses MD5 hash of URL as filename
- 24-hour TTL by default
- JSON format with metadata

### AI Agent Structure
```python
class DemographicMedicationAndAdverseEventsPrediction(dspy.Signature):
    # Predicts age group, gender, medications, and adverse events

class DemographicMedicationAndAdverseEventsPredictor(dspy.Module):
    # DSPy module that implements the prediction logic
```

## Configuration

### Environment Variables
- `LLM_BASE_URL`: Base URL for LiteLLM endpoint
- `LLM_API_KEY`: API key for the LLM service

### Cache Settings
- Location: `.cache/` directory
- TTL: 24 hours (configurable in `fetcher.py`)
- Format: JSON files

## Error Handling

The application gracefully handles:
- Network errors and timeouts
- Invalid URLs
- JSON parsing failures
- DSPy agent errors
- Cache corruption

Errors are logged but don't stop processing of other URLs.

## Performance

- **Async Processing**: Concurrent URL fetching (up to 5 simultaneous)
- **Caching**: Eliminates redundant network requests
- **Rate Limiting**: Configurable delays between requests
- **Timeout Protection**: Prevents hanging on slow websites

## Use Cases

1. **Pharmacovigilance**: Monitor patient discussions for adverse drug reactions
2. **Healthcare Research**: Analyze patient experiences across multiple sources
3. **Content Monitoring**: Track medication discussions in real-time
4. **Patient Insights**: Understand demographic patterns in medication use
5. **Safety Surveillance**: Identify emerging safety signals from patient reports

## Limitations

- Requires valid LLM API configuration for AI analysis
- Accuracy depends on the quality of source content
- May not identify all medications or adverse events
- Limited to text analysis (no image content processing)

## Contributing

Feel free to submit issues and enhancement requests. Key areas for improvement:
- Additional extraction fields
- Enhanced accuracy through prompt optimization
- Support for more content types
- Advanced filtering and search capabilities
