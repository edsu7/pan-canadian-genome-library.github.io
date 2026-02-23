---
title: FAQs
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
        "name": "FAQs"
      },
      "audience": "This guide is intended for researchers who would like to submit molecular data.",
      "datePublished": "2025-09-12T15:51:00+00:00",
      "dateModified": "2025-09-17T16:33:00+00:00",
    })}
  </script>
</Head>


# FAQs

## [Administrative Setup](#administrative-setup)

### [Q1: Who do I contact to begin the PCGL data submission process?](#administrative-setup-1)

A: Please create a ticket via email ([helpdesk@genomelibrary.ca](mailto:helpdesk@genomelibrary.ca)) with your study information to initiate the registration process. Dedicated team will work with you to guide you through DAC registration, study registration, and custom data schema definition.

### [Q2: What's the difference between PCGL administrators and study administrators?](#administrative-setup-2)

A: PCGL administrators handle technical infrastructure and system management, while study administrators manage study coordination, governance, and serve as liaisons between their research teams and PCGL administrators.

### [Q3: How long does the administrative setup process take?](#administrative-setup-3)

A: The timeline varies depending on the complexity of your study and custom data requirements. DAC registration, study registration, and user authorization typically require coordination between multiple parties. Please create a ticket via email ([helpdesk@genomelibrary.ca](mailto:helpdesk@genomelibrary.ca)) to contact your PCGL administrator for specific timelines.

### [Q4: How do I get API tokens for data submission?](#administrative-setup-4)

A: API tokens are generated as part of the authorization and access management process. Please create a ticket via email ([helpdesk@genomelibrary.ca](mailto:helpdesk@genomelibrary.ca)) to submit an access request including team member information and required access levels. Tokens can be retrieved by following the login prompt at [https://submission.genomelibrary.ca/auth/login](https://submission.genomelibrary.ca/auth/login).

- Select the desired login method  and log in using the email specified in your set up request. Note CIIogon treats different login methods with the same email as different users, as such both must exactly follow the indicated set up details

![image16](../images/image16.png "Figure 16. CIlogon page for retrieving access token. Following the login prompt, user is presented with their access token, the ability to issue a new token, information regarding the token, and information regarding the user.")

**Figure 16**. CIlogon page for retrieving access token. Following the login prompt, user is presented with their access token, the ability to issue a new token, information regarding the token, and information regarding the user.

### [Q5: What information do I need to provide for team member access?](#administrative-setup-5)

A: Provide complete team member lists, detailed role descriptions, required permission levels, institutional email addresses, and justification for requested access levels.

### [Q6: Can team members have different permission levels?](#administrative-setup-6)

A: Yes, PCGL supports role-based access control with different permission levels (submitter, reviewer, administrator) based on team member responsibilities. Permissions can be modified or configured with expiration dates upon request to ensure appropriate access management throughout the project lifecycle.


## [Data Submission](#data-submission)

### [Q1: Can clinical and molecular data be submitted by different teams or by a single team?](#data-submission-1)

A: PCGL supports parallel and decoupled submission flows. Clinical and molecular data teams can work independently on separate schedules, allowing flexible coordination based on data availability and team readiness. Additionally, the same team can handle both submission types using the appropriate workflows for each data type.


### [Q2: What's the required order for data submission steps?](#data-submission-2)

A: The registration of the participants is the first step. After that, the submission for clinical and molecular data associated with registered participants can proceed simultaneously. Finally, both teams validate their submissions.

### [Q3: Do I need to submit all the data from a project at once, or can I submit datasets as they are produced?](#data-submission-4)

A: PCGL supports incremental data submission to accommodate flexible project timelines. Once participants are registered in the system, clinical and molecular data for these participants can be submitted in smaller batches as data becomes available. This enables teams to submit data progressively rather than waiting for complete project datasets, facilitating ongoing research activities and reducing submission bottlenecks.

### [Q5: What are the system requirements for molecular data submission?](#data-submission-5)

A: Please refer to the [Prerequisites](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow/blob/main/README.md#prerequisites) for detailed system requirements including Nextflow environment setup and submission dependencies.

### [Q6: Do I need special software for clinical data submission?](#data-submission-6)

A: Clinical data submission uses API endpoints, so you only need the ability to make HTTP requests (via browser, API client, or programmatic tools) along with valid API tokens.

### [Q7: How do I format clinical data for submission?](#data-submission-7)

A: Clinical data must be formatted as Tab-Separated Values (TSV) files with specific structures for each data entity. [Download the submission templates](practice_data_submission.md#download-submission-templates) by following the steps to obtain properly formatted templates with column headers for your study's custom data schema. Download the custom schema using the [**GET /dictionary/category/\{categoryId\}**](https://submission.genomelibrary.ca/api-docs/#/Dictionary/get_dictionary_category__categoryId_) API endpoint to obtain detailed field specifications, validation rules, and column requirements to ensure data compliance with PCGL standards.

### [Q8: Where can I find test data to practice submissions?](#data-submission-8)

A: Clinical test data is provided as a [downloadable ZIP file](https://github.com/Pan-Canadian-Genome-Library/data-dictionary/raw/refs/heads/main/test_data/pcgl/test_data.zip), while molecular test data is included within the Nextflow pipeline framework. Both allow you to practice in a safe environment before submitting actual research data.

### [Q9: When submitting multiple files in a batch, do status and error responses apply to all files or individual files? How can I identify which specific file caused an error?](#data-submission-9)

A: Status and error responses vary by submission method. 

* For molecular data submissions via the Nextflow pipeline, the workflow processes files individually and generates detailed logs for each file, allowing you to identify specific files with issues.   
* For clinical data batch submissions via API endpoints, the endpoints return batch-level status information with individual error details. Please review the API response payload to pinpoint specific files which require attention.

### [Q10: How long does it typically take for data to be submitted, validated, and processed through the PCGL system?](#data-submission-10)

A: Processing times vary by submission type and data volume. 

* Clinical data submissions via API endpoints typically process within minutes.   
* Molecular data submissions via the Nextflow pipeline depend on file sizes and complexity: small datasets may process in hours while large genomics files can take several hours to days.   
* Validation occurs during submission and provides immediate feedback.   
* For specific timeline estimates based on your data volume, please consult with your PCGL administrator or refer to the testing documentation for performance benchmarks.

### [Q11: Is it possible to update data submitted to the PCGL?](#data-submission-11)

A: Yes, it is possible to append new data to an existing record (e.g. on submission an optional field was left blank but more info was found), or replace existing data (e.g. correcting errors in data). Note only PCGL admin can perform this step. To do so, please email [helpdesk@genomelibrary.ca](mailto:helpdesk@genomelibrary.ca), and cc [kbegley@genomelibrary.ca](mailto:kbegley@genomelibrary.ca) indicating the extent of the modification and submitterIds of the records in question.

### [Q12: How to query PCGL data](#data-submission-12)

There are two methods for querying data.
 1) Bulk return data records
 2) Return specific records


#### 1) Bulk data return

To review and confirm submitted clinical data, utilizing the [**GET /data/category/\{categoryId\}/organization/\{organization\}**](https://submission.genomelibrary.ca/api-docs/#/Data/get_data_category__categoryId__organization__organization_) endpoint will return committed data:

- *categoryId* refers to the system ID associated to the versioned dictionary  
- *OrganizationId* refers to the study   
- Additional filters can be applied to refine the query  
  - EntityName : a multiple or single specific data-dictionary entity can be specified,  otherwise all entities with data pertaining to the dictionary and organization will be returned  
  - Page: Records are paginated, makes returning queries more manageable  
  - pageSize: Number of records to be returned  
  - View: Flat vs Compound. Flat returns each record per entity whereas compound returns a hierarchical structured view according to parent and child relationships. As noted in the screenshot, the compound is incompatible with the entity  filter. 

![image17a](../images/image17a.png "Figure 17a. CIlogon page for retrieving access token. Following the login prompt, user is presented with their access token, the ability to issue a new token, information regarding the token, and information regarding the user.")

**Figure 17a**. Swagger endpoint for querying data records. Input arguments include categoryId, organization name, combination of entity names (otherwise returns all entities), pagination (page number and page size) and compound vs flat view.

The following is a response in flat view. Note each record contains entity and the entity contents.

```json
{
  "pagination": {
    "currentPage": 1,
    "pageSize": 10,
    "totalPages": 2,
    "totalRecords": 20
  },
  "records": [
    {...},{...},{...},{...},{...},{...},{...},{...},
    {
      "entityName": "participant",
      "data": {
        "pcgl_study_id": "ST00000008",
        "study_id": "TEST-CA",
        "duo_modifier": [],
        "duo_permission": "DUO:0000006 (health or medical or biomedical research)",
        "pcgl_participant_id": "PT00000009",
        "submitter_participant_id": "PART_009",
        "disease_specific_modifier": []
      },
      "organization": " PCGLST00001",
      "isValid": true,
      "systemId": "19O22QRWKPT5SCO7PJIFI"
    },
    {
      "entityName": "specimen",
      "data": {
        "specimen_storage": "Frozen in -70 freezer",
        "specimen_laterality": "Left",
        "specimen_processing": "Fresh",
        "submitter_specimen_id": "SPEC_001",
        "pcgl_participant_id": "PT00000001",
        "submitter_participant_id": "PART_001",
        "age_at_specimen_collection": 45,
        "specimen_tissue_source_code": "NCIT:C12434",
        "specimen_tissue_source_term": "Blood",
        "specimen_anatomic_location_code": "ICDO3:C50.9",
        "specimen_anatomic_location_term": "Breast NOS"
      },
      "organization": " PCGLST00001",
      "isValid": true,
      "systemId": "XY1DIL4JRNWRVGJVP3A8X"
    }
  ]
}
```

**Figure 17b**. The flattened returned response of querying for data using the Swagger API containing multiple records of committed clinical data. The example shows two records: a participant and specimen record including their contents, organization, unique systemID and validation status. Additionally pagination information is provided, the example showing 10 records out of 10 / page one out of two

The following is a response in compound view. Note the outer being “participant”, which  was the initial setup during dictionary import into clinical submission. All records are then expressed as per participant. In this example, the multiple exposures are listed for the particular participant.

```json
{
  "pagination": {
    "currentPage": 1,
    "pageSize": 20,
    "totalPages": 1,
    "totalRecords": 9
  },
  "records": [
    {...},{...},{...},
    {
      "entityName": "participant",
      "data": {
        "pcgl_study_id": " PCGLST00001",
        "study_id": "TEST-CA",
        "duo_modifier": [],
        "duo_permission": "DUO:0000006 (health or medical or biomedical research)",
        "pcgl_participant_id": "PT00000004",
        "submitter_participant_id": "PART_004",
        "disease_specific_modifier": [],
        "specimens": [
          {
            "specimen_storage": "Frozen in -70 freezer",
            "specimen_laterality": "Not applicable",
            "specimen_processing": "Fresh",
            "submitter_specimen_id": "SPEC_004",
            "pcgl_participant_id": "PT00000004",
            "submitter_participant_id": "PART_004",
            "age_at_specimen_collection": 60,
            "specimen_tissue_source_code": "NCIT:C164014",
            "specimen_tissue_source_term": "Solid Tissue Sample",
            "specimen_anatomic_location_code": "ICDO3:C18.9",
            "specimen_anatomic_location_term": "Colon NOS"
          }
        ]
      },
      "organization": " PCGLST00001",
      "isValid": true,
      "systemId": "BOCXD5ZSNKQT3RKNIHO1L"
    },
    {...},{...},{...},{...},{...}
  ]
}

```
**Figure 17c**. The nested returned response of querying for data using the Swagger API containing multiple records of committed clinical data. The example shows two records: a participant and their linked specimen record.

#### 2) Return specific records

Records can be queried by ID or specific attribute using the [**GET /data/category/\{categoryId\}/organization/\{organization\}/query**](https://submission.pcgl-dev.cumulus.genomeinformatics.org/api-docs/#/Data/post_data_category__categoryId__organization__organization__query)

![image17d](../images/image17d.png "Figure 16d. Swagger endpoint for querying data records. Input arguments include categoryId, organization name, combination of entity names (otherwise returns all entities), pagination (page number and page size) and SQON arguments for record filter (see following figure for example")

**Figure 17d**. Swagger endpoint for querying data records. Input arguments include categoryId, organization name, combination of entity names (otherwise returns all entities), pagination (page number and page size) and SQON arguments for record filter (see following figure for example)

```json
{
  "op": "and",
  "content": [
    {
      "op": "in",
      "content": {
        "fieldName": "submitter_participant_id",
        "value": [
          "EXAMPLE_PARTICIPANT_01"
        ]
      }
    }
  ]
}
```

**Figure 17e**. SQON example for querying records by `submitter\_participiant\_id`. Note the field of query is specified under `fieldName` and value under `values`

The following example combining the API’s default values and SQON would return every record that references the participant `EXAMPLE\_PARTICIPANT\_01`. This includes records that use `EXAMPLE\_PARTICIPANT\_01` as a foreign key. To return only participant records, specific entities must be listed in the API’s arguments


## [Data Requirements and Templates](#data-requirements-and-templates)

### [Q1: How do I know what data fields are required for my study?](#data-requirements-and-templates-1)

A: Download the custom schema using the [**GET /dictionary/category/\{categoryId\}**](https://submission.genomelibrary.ca/api-docs/#/Dictionary/get_dictionary_category__categoryId_) API endpoint to obtain detailed field specifications, validation rules, and column requirements to ensure data compliance with PCGL standards.

### [Q2: What if my study collects data that is not part of the PCGL base model? Can I submit this additional data?](#data-requirements-and-templates-2)

A: Yes, custom data schema definition is part of the administrative setup process. Work with PCGL administrators during study registration to define custom data models that extend the PCGL base schema.

### [Q3: Can I validate the data before final submission?](#data-requirements-and-templates-3)

A: Data validation occurs automatically during submission and provides immediate feedback. PCGL currently does not provide stand-alone tools solely for data validation. 

### [Q4: Can I test the submission flows before submitting research data?](#data-requirements-and-templates-4)

A: Yes, please follow the steps in [Practice Data Submission](practice_data_submission.md) by using the provided test datasets to validate your data format, API authentication, and submission flows before submitting actual research data.



## [Troubleshooting and Support](#troubleshooting-and-support)

### [Q1: What should I do if the molecular data submission fails?](#troubleshooting-and-support-1)

A: The molecular pipeline includes comprehensive error handling and validation steps to help identify issues. Please refer to [the main repository documentation](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow/blob/main/docs/introduction.md) for troubleshooting guidance and support. 

### [Q2: How can I confirm the data was successfully submitted?](#troubleshooting-and-support-2)

A: Please query API endpoint: [GET /data/category/\{categoryId\}/organization/\{organization\}](https://submission.genomelibrary.ca/api-docs/#/Data/get_data_category__categoryId__organization__organization_) to review all the submitted clinical data. For molecular data, query API Endpoint: [GET /studies/\{studyId\}/analysis](https://file-manager.submission.dev.pcgl.sd4h.ca/swagger-ui.html#/Analysis/getAnalysisUsingGET_1) to retrieve all published molecular analysis records from the File Manager service to confirm successful data submission.

### [Q3: Where can I find more detailed technical documentation?](#troubleshooting-and-support-3)

A: Administrative procedures are documented in separate guides for PCGL operations teams. For technical details of each submission service, please refer to the following github repositories for more information: [Clinical Submission](https://github.com/Pan-Canadian-Genome-Library/clinical-submission),  [Dictionary Manager](https://github.com/Pan-Canadian-Genome-Library/dictionary-manager), [File Manager](https://github.com/Pan-Canadian-Genome-Library/file-manager), [File Transfer](https://github.com/Pan-Canadian-Genome-Library/file-transfer).  For molecular data submission workflow details, refer to the [main repository documentation](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow/blob/main/docs/introduction.md).

### [Q4: What if I need to submit data that doesn't fit the standard submission flows?](#troubleshooting-and-support-4)

A: Please create a ticket via email ([helpdesk@genomelibrary.ca](mailto:helpdesk@genomelibrary.ca)) to contact your PCGL administrator to discuss custom requirements. The system supports custom data schemas and alternative submission approaches for advanced use cases.

### [Q5 How can I get help with data submission?](#troubleshooting-and-support-5)

A: Contact the PCGL team using our helpdesk. Please email [helpdesk@genomelibrary.ca](mailto:helpdesk@genomelibrary.ca), and cc [kbegley@genomelibrary.ca](mailto:kbegley@genomelibrary.ca). 

## [Common Clinical Submission Errors](#common-clinical-submission-errors)

Upon clinical data submission, modification and/or deletion, data validation is triggered with errors reported. Each action type (submission, modification, deletion) will be accompanied with their own set of errors. Clinical submission errors are structured accordingly as so:

```shell
{
"index": "...",
"reason" : "..",
"errors": [...],
"fieldName" : "...",
"fieldValue : "..."}
```

- Index : identifies which row (zero-index based) the error occurs.  
- Reason : A generalized term describing the error  
- Errors : Information on the data’s incompatibility with the data model  
- fieldName : the column in question where the error occured  
- fieldValue: the erroneous value as per index and fieldName

### [Q1: A value must be provided for the following field](#common-clinical-submission-errors-1)

```shell
{
  "index": 12,
  "errors": [
    {
      "message": "A value is required for this field.",
      "restriction": {
        "rule": true,
        "type": "required"
      }
    }
  ],
  "reason": "INVALID_BY_RESTRICTION",
  "fieldName": "submitter_sample_id"
}
```

A value is missing for the following required field. Please provide a value for the field.

### [Q2: Record is not unique](#common-clinical-submission-errors-2)

```shell
{
  "index": 4,
  "reason": "INVALID_BY_UNIQUE",
  "fieldName": "submitter_diagnosis_id",
  "fieldValue": "PART_002_DIAGNOSIS_02",
  "matchingRecords": [
    2,
    4
  ]
}
```

Data schema requires all values for this entity’s field to be unique. The record’s field has found a duplicate value elsewhere, see “matchingRecord” for the conflicting record.

### [Q3: Foreign key missing](#common-clinical-submission-errors-3)

```shell
{
  "index": 0,
  "reason": "INVALID_BY_FOREIGNKEY",
  "fieldName": "submitter_participant_id",
  "fieldValue": "PART_001",
  "foreignSchema": {
    "fieldName": "submitter_participant_id",
    "schemaName": "participant"
  }
}
```

The record (for another entity aside from participant) refers to a foreign key “participant” valued “PART\_001” that is yet to be registered. Submit the required entity record for “PART\_001”.

### [Q4: Value does not meet regex](#common-clinical-submission-errors-4)

```shell
{
"index": 0,
"errors": [
{
  "message": "The value must match the regular expression.",
  "restriction": {
    "rule": "^ICDO3:[C][0-9]{2}(.[0-9]{1})?$|^UBERON:\\d{7,}$",
    "type": "regex"
  }
}
],
"reason": "INVALID_BY_RESTRICTION",
"fieldName": "specimen_anatomic_location_code",
"fieldValue": "ICDO3:C78.00"
}
```

The fieldValue has an extra character and should be corrected to from “ICDO3:C78.00” to “ICDO3:C78.0”. Please correct the field in question or contact PCGL admin to amend the data dictionary regex rules.

### [Q5: Provided value is not part of controlled list](#common-clinical-submission-errors-5)

```shell
{
"index": 5,
"errors": [
{
  "message": "All values in this field must match an option from the list.",
  "restriction": {
    "rule": [
      "Left",
      "Not applicable",
      "Right",
      "Unknown"
    ],
    "type": "codeList"
  },
  "invalidItems": [
    {
      "value": "Missing",
      "position": 0
    }
  ]
}
],
"reason": "INVALID_BY_RESTRICTION",
"fieldName": "specimen_laterality",
"fieldValue": ["Missing"]
}
```

The provided value does not match the controlled list of the data dictionary. Please correct the field in question or contact PCGL admin to amend the data dictionary to support your value.

## [Common Molecular Submission Errors](#common-molecular-submission-errors)

### [Q1: Workflow fails and provides the following message:](#common-molecular-submission-errors-1)

```shell
╔══════════════════════════════════════════════════════════════════════════════╗
║                        🚨 WORKFLOW STOPPED                                   ║
║              Minimum requirements for data submission not met!               ║
╚══════════════════════════════════════════════════════════════════════════════╝


🔍 Issues found:
--------------------------------------------------------------------------------


'study_id' was not provided, please provide the variable via the '--study_id' flag or in config.
'analysis_metadata' was not provided, please provide the variable via the '--analysis_metdata' flag or in config.
'file_metadata' was not provided, please provide the variable via the '--file_metadata' flag or in config.
'token' was not provided, please provide the variable via the '--token' flag or in config.
'path_to_files_directory' was not provided, please provide the variable via the '--path_to_files_directory' flag or in config
```

A: As denoted by the workflow, critical elements to run the workflow are missing. Address each missing criteria. [See input for more information](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow/blob/main/docs/input.md#required-parameters).

### [Q2: Workflow fails and provides the following message:](#common-molecular-submission-errors-2)

```shell
❌ Study: TEST

🔍 Issues found:
--------------------------------------------------------------------------------
ValueError: 500 - Error on server end. Please contact PCGL Admin for assistance
```

A: Token is invalid. Please verify the correct authorized email is being for token generation by checking the email field under “user info” in the CI logon page. If the email is correct, please contact PCGL admin to verify the proper permission has been granted.

### [Q3: Workflow completes but with failed submissions](#common-molecular-submission-errors-3)

```shell
╔══════════════════════════════════════════════════════════════════════════════════╗
║                       🎉 WORKFLOW COMPLETED! 🎉
╠══════════════════════════════════════════════════════════════════════════════════╣
║  Study: TEST-CA
║  Batch ID: batch_20251117_194944
║  Total in this batch:    5
║  ✅ Successful submissions: 0
║  ❌ Failed submissions:     5
║
║  📋 BATCH RECEIPT GENERATED:
║  📁 JSON RECEIPT Location: /home/ubuntu/molecular-data-submission-workflow/work/8d/f556f95d2c7878be7fec8ae9ecfb72/20251117_194944_batch_receipt.json
║  📁 TSV RECEIPT Location: /home/ubuntu/molecular-data-submission-workflow/work/8d/f556f95d2c7878be7fec8ae9ecfb72/20251117_194944_batch_receipt.ts

```

To troubleshoot batch submissions to understand which analysis failed at what step, one can utilize the batch receipt to identify sources of error. Please see the following link to understand the [batch receipt JSON.](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow/blob/main/docs/receipt.md) 













