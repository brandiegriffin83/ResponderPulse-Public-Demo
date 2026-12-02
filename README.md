
# ResponderPulse – First Responder Wellness Check-In Tool

## Project Overview

ResponderPulse is a wellness check-in application independently developed by Brandie Griffin as part of the Artificial Intelligence and Robotics capstone program at Houston City College.

The application helps first responders recognize general wellness patterns and access supportive resources.

This project is a proof of concept intended for educational and demonstration purposes.

## Application Features

- Home and Profile
- Wellness Check-In
- My Results
- Wellness Toolkit
- Support Resources
- Coordinator Overview
- Presentation Demo
- Two selectable appearance themes
- Temporary session-based check-in history

## Technologies Used

- Python
- Streamlit
- Requests
- GitHub
- Streamlit Community Cloud
- Flask, Google Colab, and ngrok during earlier integration testing

## Live Application

https://responderpulse-demo.streamlit.app/

## Repository

https://github.com/brandiegriffin83/ResponderPulse-Public-Demo

## System Requirements

- Python 3.10 or a compatible version
- Internet access for downloading dependencies
- A modern web browser
- Windows, macOS, or Linux

## Installation and Setup

### Step 1: Download the Repository

Clone the repository using:

```bash
git clone https://github.com/brandiegriffin83/ResponderPulse-Public-Demo.git
```

Alternatively, select Code and Download ZIP from the GitHub repository, then extract the downloaded folder.

### Step 2: Open the Project Folder

```bash
cd ResponderPulse-Public-Demo
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python -m streamlit run ResponderPulse_Public_Test_Safe.py
```

### Step 5: Open the Application

Open the local address displayed in the terminal.

The default Streamlit address is:

http://localhost:8501

No external API key is required for the current public demonstration.

## Application Architecture

The current public prototype uses Streamlit for the user interface and Python for wellness decision processing.

Check-in information is temporarily maintained using Streamlit session state.

Earlier versions used Flask, Google Colab, ngrok, and CSV storage. The public demonstration was simplified to reduce external dependencies and avoid shared storage of wellness records.

## Wellness Decision Rule

The application identifies an elevated wellness trend when all three conditions are met:

- Stress is 7 or higher.
- Sleep quality is 5 or lower.
- Energy is 5 or lower.

These are prototype thresholds and are not clinically validated.

## Reproducing the Acceptance Tests

Use fictional information only.

1. Launch the application.
2. Open the Wellness Check-In page.
3. Enter the stress, sleep, and energy values shown below.
4. Complete the remaining wellness questions using fictional answers.
5. Submit the check-in.
6. Compare the displayed result with the expected result.
7. Open My Results to verify that the check-in appears in the session history.

| Test | Stress | Sleep | Energy | Expected Result |
|---|---:|---:|---:|---|
| Normal check-in | 3 | 8 | 8 | No elevated trend |
| Elevated check-in | 8 | 4 | 4 | Elevated trend |
| Boundary test | 7 | 5 | 5 | Elevated trend |
| Below-boundary test | 6 | 5 | 5 | No elevated trend |
| High stress alone | 9 | 7 | 7 | No elevated trend |

The Presentation Demo page also provides predefined fictional scenarios for checking the decision rule.

## Earlier Integration and Testing Results

Earlier prototype testing produced the following results:

- Timed check-ins: 10 out of 10 completed within 120 seconds.
- CSV storage verification: 20 out of 20 test records saved.
- Decision-rule testing: 10 out of 10 expected results.
- API connection: HTTP status 200.
- Recorded API response time: 0.355 seconds.
- AI summary safety evaluation: improved from 4 out of 5 to 5 out of 5.
- Local fallback successfully tested when Google Colab was unavailable.

These results relate to the earlier integrated prototype and should not be interpreted as measurements of the current public architecture.

## Final Public Application Testing

On November 29, 2026, five public application acceptance checks were completed successfully, including application availability and four wellness classification scenarios.

On November 30, 2026, a readability issue involving text and background contrast was corrected. All seven application pages were subsequently reviewed for readability.

Independent reproduction by another developer remains to be verified.

## Failure Handling and Human Oversight

The earlier integrated prototype included a local decision-rule fallback when external processing became unavailable.

The current public prototype processes wellness decisions directly using Python and does not require the earlier external API.

Users may disregard automated recommendations and seek human assistance through the provided support resources.

The application does not automatically notify supervisors, counselors, police dispatch, or emergency services.

The current prototype does not implement a formal authorized human override workflow. This would require additional development and organizational review.

## Privacy and Safety

ResponderPulse is intended for fictional information only.

The application is not designed to:

- Diagnose medical or mental health conditions.
- Determine fitness for duty.
- Make disciplinary or employment decisions.
- Replace qualified healthcare professionals.
- Automatically contact emergency services.

The current public prototype uses temporary session-based information rather than shared permanent employee wellness records.

## Known Limitations

- No secure individual user authentication.
- No role-based access controls.
- No clinically validated wellness thresholds.
- No permanent wellness history in the public version.
- Public deployment requires internet access.
- Additional accessibility and security testing is required.
- Independent reproducibility has not yet been verified.
- Not approved for production or actual employee wellness monitoring.

## Future Development

Future improvements may include:

- Secure user authentication.
- Stronger privacy and security protections.
- Expanded mobile accessibility.
- Additional wellness resources.
- Professional evaluation of wellness thresholds.
- Authorized human review and override procedures.
- A controlled voluntary pilot program.

## AI Use Statement

ChatGPT by OpenAI was used to assist with Python development, troubleshooting, testing guidance, documentation, and presentation preparation.

The project developer remained responsible for reviewing the code, testing the application, evaluating results, and making final development decisions.

## Developer

Brandie Griffin

Bachelor of Applied Technology in Artificial Intelligence and Robotics

ITAI 4376 – AI Controls for Robotics

Professor Patricia McManus

Houston City College

Fall 2026

Independently developed and funded by Brandie Griffin.

## Stay Safe. You Matter.
