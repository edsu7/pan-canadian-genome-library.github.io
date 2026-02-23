---
title: Practice Data Submission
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
        "name": "Practice Data Submission"
      },
      "audience": "This guide is intended for researchers who would like to submit molecular data.",
      "datePublished": "2025-09-12T15:51:00+00:00",
      "dateModified": "2025-09-17T16:33:00+00:00",
    })}
  </script>
</Head>


# Practice Data Submission

To support successful data submission, PCGL provides comprehensive test datasets and submission templates that enable teams to practice submissions, validate system access, and ensure data compliance before submitting actual research data. These resources allow submitters to familiarize themselves with the submission process, test their technical setup, and identify potential issues in a safe environment without affecting production data.

## [Test Data for Clinical Submission](#test-data-for-clinical-submission)

To help submitters practice the clinical data submission, a dedicated test dataset is provided. This test data is specifically designed for participant registration and clinical data submission via API endpoints.  
**Download Test Data:** [Download clinical test dataset (ZIP)](https://github.com/Pan-Canadian-Genome-Library/data-dictionary/raw/refs/heads/main/test_data/pcgl/test_data.zip)

**Clinical Test Dataset Structure**

The clinical test data is organized into three categories:

```shell
test_data/
├── participant/
│   ├── Participant.tsv
│   └── Sociodemographic.tsv
├── clinical/
│   ├── Comorbidity.tsv
│   ├── Demographic.tsv
│   ├── Diagnosis.tsv
│   ├── Exposure.tsv
│   ├── Follow_Up.tsv
│   ├── Measurement.tsv
│   ├── Medication.tsv
│   ├── Phenotype.tsv
│   ├── Procedure.tsv
│   ├── Radiation.tsv
│   └── Treatment.tsv
└── biospecimen/
│   ├── Experiment.tsv
│   ├── Read_Group.tsv
│   ├── Sample.tsv
│   └── Specimen.tsv
```

**Using Clinical Test Data**

This test dataset enables practice for:

- **Participant Registration**: Use \`participant/Participant.tsv\` data to practice registering participants information.   
- **Clinical Data Submission**: Use \`clinical/\` and \`biospecimen/\` data to practice submitting clinical or biospecimen metadata through API endpoints  
- **Validation**: Practice querying API endpoints to confirm successful submissions

**Note**: Before using the test data, please update the “study\_id” field in “Participant.tsv” to match your specific study ID that was registered within the PCGL system.

**Benefits of Clinical Data Submission Testing**:

- Validate your API authentication and permissions  
- Practice the participant registration workflow  
- Test clinical data submission through API endpoints  
- Familiarize yourself with query endpoints for validation

## [Test Data for Molecular Submission ](#test-data-for-molecular-submission)

For molecular data submission practice, the [PCGL Molecular Data Submission Workflow](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow) includes comprehensive test datasets and detailed testing instructions.

**Testing Instruction**: Refer to the complete [test instructions](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow/blob/main/docs/testing.md) on how to practice molecular data submission using the provided test datasets.

**What the Test Instruction Covers**:

- **Pipeline Setup**: Instructions for configuring the Nextflow environment and dependencies  
- **Test Dataset Usage**: How to use the included test genomics files and metadata  
- **Workflow Execution**: Step-by-step guidance for running the molecular submission pipeline  
- **Output Validation**: Understanding pipeline outputs, receipts, and success indicators  
- **Troubleshooting**: Common issues and their solutions during molecular data submission

**Benefits of Molecular Data Submission Testing**:

- Validate your Nextflow environment and container setup  
- Practice with realistic genomics data files and metadata  
- Understand the automated validation and submission process  
- Familiarize yourself with pipeline outputs and receipt generation  
- Test end-to-end molecular data submission workflow


## [Download Submission Templates](#download-submission-templates)

Before beginning actual data submission, submitters should download the appropriate submission templates for their study's custom data schema.

**API Endpoint**: [**GET /dictionary/category/\{categoryId\}/templates**](https://submission.genomelibrary.ca/api-docs/#/Dictionary/get_dictionary_category__categoryId__templates)

**Purpose**: Retrieve a ZIP file containing all submission templates for your study's specific data dictionary version.

**Swagger UI**:   
![images14](../images/image14.png "Figure 14. Swagger API endpoint to return a zip file of dictionary template files. Input requires categoryId, specification for TSV or CSV.")
**Figure 14**\. Swagger API endpoint to return a zip file of dictionary template files. Input requires categoryId, specification for TSV or CSV.

**Parameters**:

- categoryId: The category identifier for the custom schema. (provided by PCGL administrators when registering the custom schema)  
- fileType: The file format type for the templates (e.g., TSV, CSV)

**Response**: Download link to a ZIP file containing template files for all data entities within the specified category.

**Usage**: Please use these templates to structure your data files according to the PCGL data model requirements for your specific study configuration.

