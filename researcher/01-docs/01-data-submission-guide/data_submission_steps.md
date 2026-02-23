---
title: Data Submission Steps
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
        "name": "Data Submission Steps"
      },
      "audience": "This guide is intended for researchers who would like to submit molecular data.",
      "datePublished": "2025-09-12T15:51:00+00:00",
      "dateModified": "2025-09-17T16:33:00+00:00",
    })}
  </script>
</Head>


# Data Submission Steps

## [Register Participant](#register_participant)

Participant metadata is the central link to the clinical and genomic data. PCGL submission service collects participant metadata such as: `submitter_participant_id`, `duo_permission`, `duo_modifier`. The combination of `duo_permission` and `duo_modifier` define the access and use of data. We use the [Data Use Ontology(DUO)](https://www.ebi.ac.uk/ols4/ontologies/duo) codes to define data access rules. As such, with consents being collected at participant level, the data access rules are defined at participant level as well. 

Participants can be registered using the [clinical submission API](https://submission.genomelibrary.ca/api-docs/#/Submission). 

### Step 0 - Return Category ID
Utilize the [**GET /study/\{studyId\}**](https://submission.genomelibrary.ca/api-docs/#/Study/get_study__studyId_) endpoint to retrieve study related information. This is a public endpoint and requires no authorization
- **Study ID**, synonymous with organization and refers to the studyID given during study registration

Success criteria:
- Verify submission was successful with 200 status code
- Endpoint returns study related information including **categoryId**

![image5a](../images/image5a.png "Figure 5a. Swagger API endpoint for returning study level information. Input for endpoint is  studyID. Note endpoint is publicly accessible.")

**Figure 5a**. Swagger API endpoint for returning study level information. Input for endpoint is  studyID. Note endpoint is publicly accessible.

```json
{
  "studyId": "PCGLST00001",
  "dacId": "DAC-001",
  "studyName": "TEST PCGL CANADA",
  "studyDescription": "...",
  "status": "ONGOING",
  "context": "CLINICAL",
  "domain": ["CANCER"],
  "participantCriteria": "age>=18",
  "principalInvestigators": ["PI_001","PI_002"],
  "leadOrganizations": ["ORGANIZATION_001","ORGANIZATION_002"],
  "collaborators": [],
  "fundingSources": ["Genome Canada"],
  "publicationLinks": [],
  "keywords": null,
  "createdAt": "...",
  "updatedAt": "...",
  "categoryId": 1
}
```
**Figure 5b**. Response following request for study information. With a successful 200 response, a category ID is returned (pertinent for the next step) and information regarding the study. 


### Step 1 \- Submit participant.tsv  
Utilize the [**POST /submission/category/\{categoryId\}/data**](https://submission.genomelibrary.ca/api-docs/#/Submission/post_submission_category__categoryId__data) endpoint to submit participant data. 

- The **categoryId** refers to the systemId of the versioned dictionary. It is provided by PCGL administrators when registering the custom schema  
- **Organization** refers to the study. This will provided by PCGL adminstrators. Otherwise review document (INSERT LINK HERE)  
- **File** is the TSV file and can be single or multiple. Must be named corresponding to the appropriate entity

Success criteria:

- Verify submission was successful with 200 status code  
- Endpoint should return a systemId for the submission termed **submissionId**, this ID will be used downstream.

![image6a](../images/image6a.png "Figure 6a. Swagger API endpoint for submitting data to clinical submission service. Inputs include categoryId, organization and CSV/TSV files corresponding to clinical data model entities. Note this endpoint is access controlled.")

**Figure 6a**. Swagger API endpoint for submitting data to clinical submission service. Inputs include categoryId, organization and CSV/TSV files corresponding to clinical data model entities. Note this endpoint is access controlled.

```json
[
	"submissionId":7,
	"status": "PROCESSING",
	"batchErrors" : [],
	"inProcessEntities" : ["participant"]
]
```

**Figure 6b**. Response following submission to clinical submission service. With a successful 200 response, a submissionID is returned, a list of submitted entities, and status “PROCESSING” to indicate data is being validated. 

### Step 2a \- Verify / Debug submission return summary  
Utilize the [**GET /submission/\{submissionId\} endpoint**](https://submission.genomelibrary.ca/api-docs/#/Submission/get_submission__submissionId_)

- **submissionId** refers to the previous submissionId generated in step 1

Success Criteria:

- Returns submitted contents, in this case participant  
- Returns status to indicate whether submitted data passes data dictionary validation. Only VALID data can be committed.  
- Returns organization/studyId  
- Return dictionary name and version

![image7a](../images/image7a.png "Figure 7a. Swagger API endpoint to return status of submission. SubmissionID from prior step is required as input. Note endpoint is access controlled.")

**Figure 7a**. Swagger API endpoint to return status of submission. SubmissionID from prior step is required as input. Note endpoint is access controlled.

```json
{
  "id": 5,
  "data": {
    "inserts": {
      .
      .
      .
      "experiment": {
        "batchName": "experiment",
        "recordsCount" : 20
      }
    },
    "updates" : null,
    "deletes" : null,
    "total": 20,
  },
  "dictionary": {
    "name": "prod_pcgl_schema",
    "version": "1.1"
  },
  "dictionaryCategory": {
    "id": 1,
    "name": "prod_pcgl_schema"
  },
  "errors": {...},
  "organization": "PCGLST00001",
  "status": "VALID",
  "createdAt": "2025-10-24T21:09:44.135Z",
  "createdBy": "PCGL100016",
  "updatedAt": "2025-10-24T21:09:46.286Z",
  "updatedBy": "PCGL100016"
}
```
**Figure 7b**. Output following querying of swagger API endpoint for a given submissionID. Contents include a summary of data modifications in terms of actions (updates, deletions, additions) and submitted data organized by entities, the data dictionary submitted against, organization name, status following validation, date of when submission occurred, a masked ID of the submitter.

### Step 2b - Verify / Debug submission return details
Utilize the [**GET /submission/{submissionId}/details endpoint**](https://submission.genomelibrary.ca/api-docs/#/Submission/get_submission__submissionId__details) endpoint
- submissionId refers to the previous submissionId generated in step 1
- **actionType** to filter by actions, default will return all types
- **Entity** to filter by entity type, default will return all entities
- **Pages** returns the paginated subset of records
- **Page size** determines number of results per page

Success Criteria:
- Returns submitted contents, in example case experiment
- Returns Errors associated with records

![image7c](../images/image7c.png "Figure 7c. Swagger API endpoint to return details of submission. SubmissionID from the prior step is required as input, along with filters for actionType and entity. Pagination is enabled by page size and page number. The endpoint allows for returning of records in a controlled manner.")

The endpoint will also identify errors in submission post validation. These errors are presented in the “error” section of the response. For a comprehensive breakdown of errors, see [FAQ section](faqs.md#common-clinical-submission-errors).  
 

```json
{
  "id": 6,
  "data": {
    "inserts": {
    .
    .
    .
    }
  },
  .
  .
  .
  "errors": {
    "inserts": {
      "specimen": [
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
      ]
    }
  },
  "organization": "PCGLST00001",
  "status": "INVALID",
  .
  .
  .
}
```

**Figure 7d**. Output response in the event validation fails, note status being `INVALID` and the list of errors.

### Step 3 \- Commit changes

Utilize the [**POST /submission/category/\{categoryId\}/commit/\{submissionId\} endpoint**](https://submission.genomelibrary.ca/api-docs/#/Submission/post_submission_category__categoryId__commit__submissionId_)

- Using the previous categoryId for the versioned dictionary and submission, the endpoint finalizes any changes and commits the new participants to the database

Success Criteria:

- Returns status code of 200

![image8a](../images/image8a.png "Figure 8a. Swagger API endpoint to finalize and commit submission records into clinical database. Required input includes categoryId and submissionId.")

**Figure 8a**. Swagger API endpoint to finalize and commit submission records into clinical database. Required input includes categoryId and submissionId.

### Step 4 \- Verify committed changes  
Utilize the **[GET /submission/\{submissionId\} endpoint](https://submission.genomelibrary.ca/api-docs/#/Submission/get_submission__submissionId_)**

- submissionId refers to the previous systemID used throughout the current step

Success Criteria:

- Returns status code of 200  
- Note the “status” of “**COMMITTED**”

```json
{
  "id": 6,
  "data": {
    "inserts": {
    .
    .
    .
    }
  },
  .
  .
  .
  "errors": {},
  "organization": "PCGLST00001",
  "status": "COMMITTED",
  .
  .
  .
}
```

**Figure 8b**\. Output response following committing of submission. Submission is organized the same but the status is altered to `COMMITTED`.

## [Submit Clinical Data](data_submission_steps.md#submit-clinical-data)

Clinical data consists of all clinical data entities defined in the PCGL Base Schema. While these entities serve as a reference, you can also define your own entities and create your custom schema. For the purpose of this instruction, we will use the base schema clinical entities as an example. 

Clinical data can be submitted in parallel with molecular data. Before the submission, format the clinical data based on the registered dictionary. 

### Step 0 - Return Category ID
Utilize the [**GET /study/\{studyId\}**](https://submission.genomelibrary.ca/api-docs/#/Study/get_study__studyId_) endpoint to retrieve study related information. This is a public endpoint and requires no authorization
- **Study ID**, synonymous with organization and refers to the studyID given during study registration

Success criteria:
- Verify submission was successful with 200 status code
- Endpoint returns study related information including **categoryId**

![image9a](../images/image5a.png "Figure 9a. Swagger API endpoint for returning study level information. Input for endpoint is  study\ID. Note endpoint is publicly accessible.")

**Figure 9a**. Swagger API endpoint for returning study level information. Input for endpoint is  studyID. Note endpoint is publicly accessible.

```json
{
  "studyId": "PCGLST00001",
  "dacId": "DAC-001",
  "studyName": "TEST PCGL CANADA",
  "studyDescription": "...",
  "status": "ONGOING",
  "context": "CLINICAL",
  "domain": ["CANCER"],
  "participantCriteria": "age>=18",
  "principalInvestigators": ["PI_001","PI_002"],
  "leadOrganizations": ["ORGANIZATION_001","ORGANIZATION_002"],
  "collaborators": [],
  "fundingSources": ["Genome Canada"],
  "publicationLinks": [],
  "keywords": null,
  "createdAt": "...",
  "updatedAt": "...",
  "categoryId": 1
}
```
**Figure 9b**. Response following request for study information. With a successful 200 response, a category ID is returned (pertinent for the next step) and information regarding the study. 

### Step 1: Upload Clinical Data  
Use the [**POST /submission/category/\{categoryId\}/data endpoint**](https://submission.genomelibrary.ca/api-docs/#/Submission/post_submission_category__categoryId__data), upload the formatted TSV files: 

![image10a](../images/image6a.png "Figure 8a. Swagger API endpoint for submitting data to clinical submission service. Inputs include categoryId, organization and CSV/TSV files corresponding to clinical data model entities. Note this endpoint is access controlled.")

**Figure 10a**. Swagger API endpoint for submitting data to clinical submission service. Inputs include categoryId, organization and CSV/TSV files corresponding to clinical data model entities. Note this endpoint is access controlled.

### Step 2A \- Verify submission  
Utilize the [**GET /submission/\{submissionId\} endpoint**](https://submission.genomelibrary.ca/api-docs/#/Submission/get_submission__submissionId_)

- submissionId refers to the previous systemID generated in step 1

Success Criteria:

- Returns submitted contents, in this case exposure  
- Returns status to indicate whether submitted data passes data dictionary validation. Only VALID data can be committed.  
- Returns organization/studyId  
- Return dictionary name and version

![image11a](../images/image7a.png "Figure 11a. Swagger API endpoint to return status of submission. SubmissionID from prior step is required as input. Note endpoint is access controlled.")

**Figure 11a**. Swagger API endpoint to return status of submission. SubmissionID from prior step is required as input. Note endpoint is access controlled.

```json
{
  "id": 5,
  "data": {
    "inserts": {
      .
      .
      .
      "experiment": {
        "records": [
          {
            .
            .
            .
            "submitter_experiment_id": "EXP_003"
          }
        ],
        "batchName": "experiment"
      }
    }
  },
  "dictionary": {
    "name": "prod_pcgl_schema",
    "version": "1.1"
  },
  "dictionaryCategory": {
    "id": 1,
    "name": "prod_pcgl_schema"
  },
  "errors": {},
  "organization": "PCGLST00001",
  "status": "VALID",
  "createdAt": "2025-10-24T21:09:44.135Z",
  "createdBy": "PCGL100016",
  "updatedAt": "2025-10-24T21:09:46.286Z",
  "updatedBy": "PCGL100016"
}
```

**Figure 11b**. Output following querying of swagger API endpoint for a given submissionID. Contents include the submitted data organized by entities, the data dictionary submitted against, organization name, status following validation, date of when submission occurred, a masked ID of the submitter.

The endpoint will also identify errors in submission post validation. These errors are presented in the “error” section of the response. For a comprehensive breakdown of errors, see [FAQ section](faqs.md#common-clinical-submission-errors).  
 

```json
{
  "id": 6,
  "data": {
    "inserts": {
    .
    .
    .
    }
  },
  .
  .
  .
  "errors": {
    "inserts": {
      "specimen": [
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
      ]
    }
  },
  "organization":  "PCGLST00001",
  "status": "INVALID",
  .
  .
  .
}
```

**Figure 11c**. Output response in the event validation fails, note status being `INVALID` and the list of errors.

### Step 2B. Understanding Submission Errors

During submission verification, a validation status is reported. If the status is “invalid”, additional context is provided through the “errors” section of the response. The errors can help debug issues in the clinical data for correction. [See FAQ section for examples of errors encountered when submitting clinical data.](faqs.md#common-clinical-submission-errors)

Step 3: Commit Submission   
Utilize the [POST /submission/category/\{categoryId\}/commit/\{submissionId\} endpoint](https://submission.genomelibrary.ca/api-docs/#/Submission/post_submission_category__categoryId__commit__submissionId_)

- Using the previous system IDs for the versioned dictionary and submission, the endpoint finalizes any changes and commits the new participants to the database

Success Criteria:

- Returns status code of 200

Inputs:
- *categoryId*: the dictionary ID.   
- *submissionId*: Returned from step 1\.

![image12a](../images/image8a.png "Figure 12a. Swagger API endpoint to finalize and commit submission records into clinical database. Required input includes categoryId and submissionId.")

**Figure 12a.** Swagger API endpoint to finalize and commit submission records into clinical database. Required input includes categoryId and submissionId.

```json
{
  "id": 34,
  "data": {
    "inserts": {
    .
    .
    .
    }
  },
  .
  .
  .
  "errors": {},
  "organization":  "PCGLST00001",
  "status": "COMMITTED",
  .
  .
  .
}
```

**Figure 12b**\. Output response following committing of submission. Submission is organized the same but the status is altered to `COMMITTED`.

## [Submit Molecular Data](#submit-molecular-data)

The Pan-Canadian Genome Library (PCGL) provides a Nextflow-based pipeline to simplify and automate the submission of molecular genomics data to the PCGL repository. The [PCGL Molecular Data Submission Workflow](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow) has adopted an nf-core framework and best practice guidelines to ensure reproducibility, portability and scalability.

Molecular data consists of raw molecular data files (e.g. sequencing reads), as well as any associated file metadata (data that describes your data). Raw molecular data is submitted to The Secure Data For Health (SD4H). SD4H is responsible for processing your study’s molecular data according to the processing pipeline.

**What This Workflow Does For You**

- Validates your data before submission to catch errors early  
- Automates complex submission steps reducing manual work from days to hours  
- Ensures compliance with PCGL data model and requirements  
- Provides clear feedback with detailed reports on success/failure status  
- Handles large-scale submissions efficiently with batch and parallel processing  
- Maintains audit trails for regulatory compliance and tracking

**Getting Started**  
Please follow the [instructions](https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow/blob/main/README.md) in Github to get started. Please also note for the workflow to successfully proceed, all prior dependencies must be met.

1) Participants must be registered, the workflow does not handle this use case and submitters must use [the documented steps.](data_submission_steps.md#submit-clinical-data)  
2) Submitters should follow the data dictionary and note the relationship dependencies. Biospecimen entities such as specimen, sample, read group and experiment data can be consumed by the workflow.

**Alternative Approach**  
The PCGL Molecular Data Submission Workflow is a wrapper around multiple PCGL submission services. For advanced users who prefer to interact directly with these underlying services rather than using the automated Nextflow pipeline, [separate instructions](https://docs.google.com/document/d/1yhDada-faWXvHIvzGgb4Zw2IAAcRTO15y7lJNcRxiPQ/edit?tab=t.0) are available for direct service integration and API usage.

## [Confirm Data Submission](#confirm-data-submission)

We highly recommend that you go through the data and verify that:

* All data entities defined in the dictionary are submitted.  
  * Verify that the total number of records per entity reflects the updated record count. There is not an innate mechanism to do this, so a query and traversal of data is required to perform the check.  
* All required fields are submitted.   
  * When submitting a clinical entity, a check for required is enforced. If the submission is valid and committed, then this criteria is satisfied.  
* Some fields(e.g. submitter\_participant\_id, submitter\_specimen\_id) follow certain validation rules, please ensure to submit correct values.   
  * When submitting a clinical entity, a validation check according to the various field specific rules occurs. If the submission is valid and committed, then this criteria is satisfied.

### Query Committed Data in Clinical System

To review and confirm submitted data, see [data querying section under FAQ](faqs.md#data-submission-12).

### Query Published Analysis in File Manager

Once molecular data has been submitted through the pipeline, you can validate successful submission by querying the File Manager API to retrieve all published analysis records for your study. This query endpoint serves as the final validation step to ensure your molecular data submission workflow is completed successfully and your data is available in the PCGL system.

**API Endpoint**: [**GET /studies/\{studyId\}/analysis**](https://file-manager.submission.genomelibrary.ca/swagger-ui.html#/Analysis/getAnalysisUsingGET_1) 

**Purpose**: Retrieve all published molecular analysis records from the File Manager service to confirm successful data submission.

**Swagger UI:**  
![image13a](../images/image13a.png "Figure 13a. Swagger API endpoint for returning analysis meatadata from file manager. The inputs include analysisState, number of records (affecting page count), offset and the organization/study.")

**Figure 13a**.  Swagger API endpoint for returning analysis metadata from file manager. The inputs include analysisState, number of records (affecting page count), offset and the organization/study.

**Required Parameters:**
- analysisStates : Default `PUBLISHED`. Other analysis states are not relevant, however for [definitions see overture documentation.](https://docs.overture.bio/docs/core-software/Song/Usage/publication-controls)
- studyId: PCGL registered study
- limit : the number of records to return
- offset : number of records to skip when returning 

**Example API Response:**

Below is an example of the API response structure showing published analysis records:

```json
{
 "analyses": [
   {
     "analysisId": "a5099039-fdf1-4a88-8990-39fdf19a88e3",
     "studyId": " PCGLST00001",
     "analysisState": "PUBLISHED",
     "createdAt": "2025-09-09T21:48:50.941736",
     "updatedAt": "2025-09-09T21:49:06.054885",
     "firstPublishedAt": "2025-09-09T21:49:06.052778",
     "publishedAt": "2025-09-09T21:49:06.052778",
     "analysisStateHistory": [
       {
         "initialState": "UNPUBLISHED",
         "updatedState": "PUBLISHED",
         "updatedAt": "2025-09-09T21:49:06.052778"
       }
     ],
     "files": [
       {
         "objectId": "0723b409-32fe-5c19-9408-57217ec1e2a3",
         "studyId": " PCGLST00001",
         "fileName": "test_rg_3.v2.bam",
         "fileSize": 14911,
         "fileType": "BAM",
         "fileMd5sum": "178f97f7b1ca8bfc28fd5586bdd56799",
         "fileAccess": "controlled",
         "dataType": "Aligned reads"
       }
     ],
     "analysisType": {
       "name": "sequenceAlignment",
       "version": 3
     },
     "workflow": {
       "workflow_url": "https://github.com/Pan-Canadian-Genome-Library/molecular-data-submission-workflow",
       "workflow_name": "molecular-data-submission-workflow",
       "workflow_version": "1.0.0",
       "submitter_workflow_id": "WF_004"
     },
     "genome_build": "GRCh38",
     "data_category": "Genomics",
     "submitter_analysis_id": "analysis_004",
     "submitter_experiment_id": "EXP_004"
   }
 ],
 "totalAnalyses": 13,
 "currentTotalAnalyses": 13
}
```
**Figure 13b**. Response from paginated File manager API, contents include information about the analysis’s state, timepoints and ID, as well as file info and metadata.

**Understanding the Response**

The API response provides comprehensive information about your submitted molecular data organized into several categories:

- **System Generated Fields**: analysisId, analysisState, publishedAt, createdAt, updatedAt, firstPublishedAt, analysisStateHistory, objectId

- **File Information (from file\_metadata)**: files (fileName, fileType, fileSize, fileMd5sum, fileAccess, dataType)

- **Workflow Information (from workflow\_metadata)**: workflow (submitter\_workflow\_id, workflow\_name, workflow\_version, workflow\_url)

- **Analysis Metadata Fields (from analysis\_metadata)**: submitter\_analysis\_id, submitter\_experiment\_id, data\_category, genome\_build, analysisType, studyId

