
# Question Book

This document provides a guide on the types of questions you can ask the rainfall and crop yield question-answering systems.

## Rainfall QA System

The rainfall QA system can answer questions about rainfall comparisons between two states over a specified number of years.

### Supported Question Formats:

*   `compare rainfall in [State 1] and [State 2] over the last [X] years`
*   `what is the difference in rainfall between [State 1] and [State 2] for the last [X] years`
*   `compare rainfall in [State 1] and [State 2]` (defaults to the last 5 years)

### Examples:

*   `compare rainfall in Maharashtra and Gujarat over the last 10 years`
*   `what is the difference in rainfall between Tamil Nadu and Kerala for the last 5 years`
*   `compare rainfall in Assam and Bihar`

## Crop Yield QA System

The crop yield QA system can answer questions about the yield of specific crops in different taluks.

### Supported Question Formats:

#### Get the yield of a single crop:

*   `what is the yield of [Crop] in [Taluk]`

#### Compare the yield of two crops:

*   `compare the yield of [Crop 1] and [Crop 2] in [Taluk]`

### Examples:

*   `what is the yield of maize in Gokak`
*   `compare the yield of maize and wheat in Gokak`
*   `what is the yield of ragi in Belagavi`
*   `compare the yield of jowar and bajra in Athani`
