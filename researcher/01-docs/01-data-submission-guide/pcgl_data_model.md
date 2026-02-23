---
title: PCGL Data Model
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
        "name": "PCGL Data Model"
      },
      "audience": "This guide is intended for researchers who would like to submit molecular data.",
      "datePublished": "2025-09-12T15:51:00+00:00",
      "dateModified": "2025-09-17T16:33:00+00:00",
    })}
  </script>
</Head>


# PCGL Data Model

PCGL has developed a participant-centric and ontology-driven data model. It has a modular and extensible design that supports the submission, integration, and dissemination of heterogeneous clinical and molecular data from diverse domains. 

**Clinical data** is organized into logical entities based on related concepts, such as patient demographics, diagnosis, treatment history, and follow-up outcomes. Each of these entities will be submitted as tab-separated values (TSV/CSV) files, which provide a standardized and human-readable format for structured data submission.

**Molecular data**, on the other hand, includes a range of data files from high-throughput experiments, such as short-read or long-read sequencing, along with the necessary associated metadata. At first, PCGL will be focusing on short-read whole-genome sequencing (WGS) and RNA-Seq, followed by long read sequencing. Subsequently, additional assays will be added. This metadata captures important contextual information about the molecular files including sample identifiers, file types, formats, and analysis parameters, ensuring that molecular datasets are interpretable, reproducible and properly linked to the corresponding clinical records. 

To ensure the collection of high-quality data, PCGL has established a comprehensive **data dictionary** that defines the structure, format, and meaning of each data element. This dictionary serves as a critical reference for both data contributors and analysts. In addition to defining the data model, the dictionary also specifies a set of data validation rules that are automatically applied at the time of data submission. These validations help maintain consistency, accuracy, and completeness across submitted datasets.

Data model defines the highest level logic of the entities and their relationships between them (**Figure 3**). Data dictionary defines the variables, definitions, permissible values, and data types. Data schema is the technical implementation of the dictionary enforcing how the data will be stored in the database.

## [Three-Tiered Schema Structure](#three-tiered-schema-structure)

The PCGL data model adopts a three-tiered schema structure: **Base, Extension, and Custom**. This structure ensures that all submitted data not only aligns with PCGL standards through rigorous quality and compliance validations defined in Base schema, but also allows flexibility and enhances data diversity by incorporating unique attributes specific to each study.
![image2](../images/image2.png "Three-tiered Schema illustrating the Base, Extension and Custom schema system. (1) Base consists of standardized, ontology-driven fields that are defined and maintained by PCGL. This Base schema powers the Research Portal to ensure consistency and interoperability across datasets. (2) Extension schema consists of study-specific entities and fields that are collaboratively developed by PCGL and the respective study. This allows for precise, study-specific needs without affecting standardized fields of the Base schema. (3) Custom schema is tailored to individual studies and represents the complete study schema. It is managed and versioned by the Dictionary Manager.")
**Figure 2**. Three-tiered Schema illustrating the Base, Extension and Custom schema system. (1) Base consists of standardized, ontology-driven fields that are defined and maintained by PCGL. This Base schema powers the Research Portal to ensure consistency and interoperability across datasets. (2) Extension schema consists of study-specific entities and fields that are collaboratively developed by PCGL and the respective study. This allows for precise, study-specific needs without affecting standardized fields of the Base schema. (3) Custom schema is tailored to individual studies and represents the complete study schema. It is managed and versioned by the Dictionary Manager.

## [Extensible Data Model](#extensible-data-model)

The extensible design of the PCGL model allows studies to propose additional fields or entities as Extensions, which are formally reviewed, versioned, and registered (**Figure 3**). This approach ensures that unique study requirements can be accommodated without compromising overall interoperability and harmonization.


![image3](../images/image3.png "Figure 3. Entity relationship diagram of the usage of PCGL’s extension data model relative to downstream services. The PCGL data model is split into two sections, Base and Extension, that become the Custom schema. Base is maintained by the PCGL administrator and represents basic fields to enable standardized research portal navigation. The extension is requested by data submitters to suit their specific use case. Once the custom schema is assembled, the PCGL administrator manages the data model through the dictionary manager and makes it available through the data submission service enabling data submitters to upload data.")

**Figure 3**. Entity relationship diagram of the usage of PCGL’s extension data model relative to downstream services. The PCGL data model is split into two sections, Base and Extension, that become the Custom schema. Base is maintained by the PCGL administrator and represents basic fields to enable standardized research portal navigation. The extension is requested by data submitters to suit their specific use case. Once the custom schema is assembled, the PCGL administrator manages the data model through the dictionary manager and makes it available through the data submission service enabling data submitters to upload data.

The Base schema defines ontology-coded fields and powers the Research Portal to provide a unified platform where researchers can explore, query and analyze harmonized datasets, so as to foster reproducible research within the PCGL ecosystem.

This framework balances the need for comprehensive data submission with minimal burden on data submitters to ensure an efficient submission process. Data captured through Extensions is not searchable through Research Portal. Base and Extension data are fully downloadable to support further analysis and automated data curation at later stages.

## [Base Schema](#base-schema)

The PCGL Base schema provides the foundation for all studies. The current version ([PCGL Base Schema V1.0](https://dictionary-viewer.submission.genomelibrary.ca/api-docs/)) consists of 22 entities organized into six domains: ADMIN, DATA ACCESS, PARTICIPANT, BIOSPECIMEN, CLINICAL, and ANALYSIS. All entities under ADMIN, DATA ACCESS, PARTICIPANT must be submitted. Each entity has defined a set of either required or optional fields to guide standardized data submission. Figure 4 illustrates the organization of the Base schema, including defined entity cardinalities and relationships.  


![image4](../images/image4.png "Figure 4. Entity relationship diagram of the PCGL Base schema Prod V1.0. Entities represent a group of similarly organized fields. Entities are additionally organized into groups. Each group has a specific medium of management and responsibility.")

**Figure 4**\. Entity relationship diagram of the PCGL Base schema Prod V1.0. Entities represent a group of similarly organized fields. Entities are additionally organized into groups. Each group has a specific medium of management and responsibility.


All entities in the PCGL data model are organized into a hierarchical structure with each entity logically linked to others based on data relationships. To illustrate this structure:

* To register a PCGL Participant, a study must always submit information for the Study, DAC, Participant and Sociodemographic entities, even though no additional data in CLINICAL, BIOSPECIMEN, or ANALYSIS domains are available at the time of submission.
* If a study has collected data in the CLINICAL domain, they are encouraged to submit additional entities such as Diagnosis, Treatment, or Follow Up, etc. For example, if a participant’s cancer diagnosis and treatment history have been recorded, the study should submit the Diagnosis entity detailing the cancer type and staging, and the Treatment entity describing therapies administered, ensuring all required fields within those entities are completed. 
* If sequencing analysis has been performed for a Participant, the relevant BIOSPECIMEN and ANALYSIS entities such as Specimen, Sample, Experiment, Analysis, Workflow and File must also be submitted. Additionally, if raw sequencing reads are included, the Read Group entity is required to capture information about sequencing libraries and read level metadata.

This structure provides two key layers of flexibility within the PCGL data model: 

1. It allows studies to submit only the data relevant to their scope, enabling studies to contribute data incrementally without requiring complete datasets across all domains.  
2. It supports parallel and decoupled submission workflows, meaning that the clinical and molecular data can be submitted by different teams on independent schedules once the participant has been registered.

The data model captures different kinds of information in entities which are grouped into various domains as per the legend in Figure 4. Each domain is managed through a different system. Downstream data users must indicate which domain and data type to access.

- Admin and Data Access : TBD  
- Participant, Biospecimen, and Clinical data : Data submission portal and [associated APIs](data_submission_steps.md#submit-clinical-data)  
- Sociodemographics : TBD  
- Analysis : [Submission workflow](data_submission_steps.md#submit-molecular-data)

Further details of the Base schema Prod V1.0 are available in the [data dictionary viewer](https://dictionary-viewer.submission.genomelibrary.ca/), detailing all fields, definitions, terminology bindings, and value sets established through PCGL’s data modeling work. Each field is characterized by a set of attributes described in Table 1, which are of particular importance for understanding PCGL Base schema.

Table 1\. Description of Field Attributes in the PCGL Base Schema

| Attribute | Description |
| :---- | :---- |
| Domain | The broad subject area or conceptual grouping to which the entity belongs. Domains help categorize entities logically (e.g., CLINICAL, BIOSPECIMEN, DATA ACCESS). |
| Entity | The specific table in the schema that organizes related fields into a coherent data structure (e.g., Participant, Diagnosis, Study, Specimen). |
| Field | The name of the data element within the entity, representing a specific piece of information to be collected (e.g., age\_at\_diagnosis, study\_id). |
| Requirements | Indicates whether the field is Required (must be provided) or Optional (may be left blank) when submitting data to PCGL. |
| Field Description | A brief, clear explanation of what the field captures, helping users understand its meaning and appropriate use. |
| Type | Defines the expected data type or format for the field value, such as string, integer, boolean. |
| Permissible Values | Specifies the allowed or expected values for the field, often defined by a controlled vocabulary, enumeration list, or reference ontology term in CURIE format. |
| Examples | Illustrative values showing the expected format and content for the field. |
| Notes | Provides any additional clarifications, usage instructions, business rules, or special considerations that users should be aware of when populating the field (e.g., formatting expectations, how missing data should be handled, or validation tips). |

## [Data Organization](#data-organization)

[To effectively wrangle data for submission into PCGL](administrative_prerequisites.md), please be mindful of several key points

### [Study Id](#study-id)

As part of administrative prerequisites, studies will be given unique study ID codes or utilize an agreed upon study code between admin. Said study code primarily used for communication and project tracking. Following successful registration, study IDs will be assigned a PCGL study ID which will be used downstream in API calls (e.g. submission, querying and retrieval). PCGL study IDs will follow the convention: “PCGLST8888”).

### [Submitter IDs](#submitter-ids)

For clinical data entities, records are identified via a submitter ID (e.g. participant through submitter_participant_id and treatment through submitter_treatment_id). Some key considerations regarding submitter IDs:
* Should be anonymized from data submitter’s end
* Data submitters should maintain records of mappings of PCGL submitter IDs with respect to their internal IDs
* Following ingestion, the record will be further anonymized with a PCGL system ID (e.g. `StudyX_ParicipantA` → `PT000001`)
* Only the PCGL system ID will be exposed downstream
* The same submitter ID can be used for multiple entities. For example, “TEST-000001” can be used for the entities: participant, specimen, and sample. Please keep in mind, this scenario **ONLY** works for 1:1:1 relationships and further planning is required for one:many relationships. For example,examples. 1 participant : multiple samples : each with WGS, RNA-Seq, Long read sequencing, each record will need it’s own ID)
- The following document will be specific guidance for Canadian Precision Health initiative (CPHI) [follow the structure of “4CharacterProjectCode-SixDigitNumber” (e.g. TEST-000001)](https://docs.google.com/document/d/1KPE8kTUUNnP_NOmtnEgRzW3fBSgv7JCFY7ejpUGpsy0/edit?tab=t.0#heading=h.25eiv22lqznk)  


### [Analysis vs Biospecimen Entities](#analysis-entities-vs-biospecimen-entities)

We recognize that teams are structured differently across various studies. For example, in some studies,molecular data is managed by a sequencing center that operates independently  from the clinical data team. 

​​In such cases, both teams can provide representatives: one to manage clinical data and another to handle molecular data. However, this separation creates potential overlap in responsibilities for biospecimen entities, since biospecimens must be registered before molecular data submission can proceed. This overlap can be addressed through one of the following approaches:

* Clinical team pre-registration: The clinical team registers required biospecimen entities such as specimen and sample, and shares the submitter IDs with the molecular team to further register entities such as experiment and read_group.
* Information handoff: The clinical team provides sufficient information of biospecimen entities such as specimen and sample for the molecular team to register all biospecimens independently.



