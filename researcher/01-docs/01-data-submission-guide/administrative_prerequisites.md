---
title: Administrative Prerequisites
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
        "name": "Administrative Prerequisites"
      },
      "audience": "This guide is intended for researchers who would like to submit molecular data.",
      "datePublished": "2025-09-12T15:51:00+00:00",
      "dateModified": "2025-09-17T16:33:00+00:00",
    })}
  </script>
</Head>

# Administrative Prerequisites

Before data submitters can begin their submission process, several administrative steps must be completed by PCGL administrators in collaboration with the Study administrative team. These prerequisite steps establish the foundational infrastructure required for data submission:

## [DAC, Study, and Custom Schema Registration](#dac,-study,-and-custom-schema-registration)

The initial setup phase requires coordination between the Study administrative team and PCGL administrators to establish the necessary organizational and technical framework:

- **Data Access Committee (DAC) Registration**: Each study must have an associated DAC registered in the PCGL system to manage data access permissions and governance policies.  
- **Study Registration**: The research study must be formally registered within the PCGL system, including study metadata and research objectives.  
- **Custom Schema Registration**: Studies may require custom data models that extend the PCGL base schema to accommodate specific research requirements and data types.

**What Study Needs to Provide:**

- Study documentation (e.g, metadata, ethics approvals)   
- Dac information determined by signed data sharing agreement  
- Custom schema field specifications

**Getting Started:** Please email ([helpdesk@genomelibrary.ca](mailto:helpdesk@genomelibrary.ca)) to contact the PCGL administrator or support team with your Study, Dac and Custom schema information to initiate the registration process. They will guide you through the required documentation and setup procedures.

**Note**: The detailed procedures for DAC registration, study registration, and custom schema registration are technical administrative processes that require PCGL administrator involvement. These procedures are documented in separate administrative guides specifically designed for PCGL operations teams.

## [Authentication and Access Management](#authentication-and-access-management)

To perform any of the described steps as study administrator or data submitter, one will have to utilize authentication to determine one’s role, scope of privileges and interactable studies: 

- **User Authorization**: Study members must be granted appropriate permissions within the PCGL system to submit and manage data for their registered studies.  
- **API Token Generation**: Data submitters and Study Admins require valid API tokens with study-specific permissions to authenticate with PCGL submission endpoints.  
- **Role-Based Access Control**: Different team members may require different permission levels (e.g., study administrator, data submitter) based on their responsibilities within the study.

**What Study Needs to Provide**:

- List of submission team members who require system access with institutional email addresses and affiliation verification  
- Detailed role descriptions and required permission levels for each team member, with the justification for access levels requested

**Getting Started**: Please email the helpdesk([helpdesk@genomelibrary.ca](mailto:helpdesk@genomelibrary.ca)) to contact the PCGL administrator or support team providing your submission team members’ information and required access levels. They will guide you through the required documentation and setup procedures.

**Note**: The authorization workflows, permission management, and access control procedures involve sensitive security configurations and are addressed in separate administrative guides specifically designed for PCGL operations teams.

