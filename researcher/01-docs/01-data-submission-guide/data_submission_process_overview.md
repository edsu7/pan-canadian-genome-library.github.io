---
title: Data Submission Process Overview
description: This content is still in development. Please check in the future for updates.
---

import Head from '@docusaurus/Head';

<Head>
  <script type="application/ld+json">
    {JSON.stringify({
      "@context": "https://schema.org",
      "@type": "LearningResource",
      "http://purl.org/dc/terms/conformsTo": {
        "@type": "CreativeWork",
        "identifier": "https://bioschemas.org/profiles/TrainingMaterial/1.0-RELEASE"
      },
      "name": "Research Portal",
      "description": "This is the PCGL guide for researchers aiming to submit molecular to the .",
      "url": "https://pan-canadian-genome-library.github.io/researcher/docs/data-submission",
      "learningResourceType": "documentation",
      "inLanguage": ["en-US"],
      "license": "https://creativecommons.org/licenses/by-sa/4.0/",
      "keywords": "research portal, PCGL, researcher guide",
      "author": {
        "@type": "Organization",
        "name": "Data Submission Process Overview"
      },
      "audience": "This guide is intended for researchers who would like to submit molecular data.",
      "datePublished": "2025-09-12T15:51:00+00:00",
      "dateModified": "2025-09-17T16:33:00+00:00",
    })}
  </script>
</Head>


# Data Submission Process Overview

The PCGL data submission process follows a structured flow that involves both administrative setup and data submitter actions. 

## [Key Roles and Responsibilities](#key-roles-and-responsibilities)

- **PCGL Administrator**: A PCGL representative responsible for system, user, and data management  
- **Study Administrator**: A study coordinator or project manager responsible for communication with PCGL administrators, coordinating data submission  
- **Data Submitter**: A study team member responsible for data preparation and submission

## [Required background knowledge](#required-background-knowledge)

- Study Administrator  
  - [Able to provide program related info](administrative_prerequisites.md)  
- Data Submitter  
  - [A viable PCGL Access token](faqs.md#data-submission-4)
  - Submitting clinical data  
    - Experience using swagger API UI or programmatically (to be replaced by a UI)  
    - Familiarity with their data model and able to work with PCGL administrators to identify entities/fields for extensions  
    - Working with CSV/TSV and data wrangling  
  - Submitting molecular data  
    - Be comfortable working in terminal/command line  
    - Access to a high performance cluster  
    - [Access to a compute environment that meets the software requirements](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow?tab=readme-ov-file#prerequisites) 

## [Administrative Setup](#administrative-setup)

Before data submission can begin, PCGL administrators work with study teams to establish the foundational infrastructure, including the registration of Data Access Committee (DAC), study, and custom data schema, and user authorization. Please go to the section [Administrative Prerequisite](administrative_prerequisites.md) for more information.

## [Data Submitter Actions](#data-submitter-actions)

Once administrative setup is complete, data submission follows a structured flow:

**Step 1: Register Participant** (Required First Step)

- Participant registration MUST be completed before any other data submission  
- Clinical data teams may submit  participant data via [Clinical Submission API Endpoints](https://submission.genomelibrary.ca/api-docs/#/)

**Steps 2a/2b: Parallel Data Submission** (Can proceed simultaneously)

2a. Submit Clinical Data - Clinical entities (demographics, diagnoses, treatments, and more) or biospecimen entities (specimen, sample, experiment, read_group) are submitted through [Clinical Submission API Endpoints](https://submission.genomelibrary.ca/api-docs/#/)  
2b. Submit Molecular Data \- Genomics data files and associated metadata are submitted using the [PCGL Molecular Data Submission Workflow](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow), including any missing biospecimen entities when needed

**Note**: Clinical and molecular data submission can be performed by different teams working independently or by the same team depending on project organization.

**Step 3: Confirm Data Submission**

- Both clinical and molecular teams validate their submissions by querying respective API endpoints

**Figure 1** illustrates the complete submission flow:


![image1](../images/image1.png "Figure 1. Action flow chart to enable clinical and molecular submission upload. Firstly, study and PCGL administrators work together to register the DAC, complete the study registration and determine the custom data schema. The data submitter then proceeds by registering participants. With participants registered, the data submitter can progress with molecular and/or clinical data submission in parallel. Once data submission is complete, data submitter and PCGL administrator verify data completeness.")

**Figure 1**\. Action flow chart to enable clinical and molecular submission upload. Firstly, study and PCGL administrators work together to register the DAC, complete the study registration and determine the custom data schema. The data submitter then proceeds by registering participants. With participants registered, the data submitter can progress with molecular and/or clinical data submission in parallel. Once data submission is complete, data submitter and PCGL administrator verify data completeness.


