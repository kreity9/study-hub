# Azure golf course: assembles COURSE (content) and ACT (match / order / fill activities).
from azure_m1_4 import M1, M2
from azure_m3_4 import M3, M4
from azure_m5_6 import M5, M6
from azure_m7_8 import M7, M8, CHECKLIST

L = "https://learn.microsoft.com/en-us/"
SOURCES = [
 ("AZ-900 study guide, skills measured as of July 20, 2026 (the spine of this course)", L + "credentials/certifications/resources/study-guides/az-900"),
 ("Azure Fundamentals certification page: 45 minutes, proctored, Certiport for students, ACE credit, price by country", L + "credentials/certifications/azure-fundamentals/"),
 ("Describe cloud computing module (CapEx/OpEx, consumption-based model, cloud models)", L + "training/modules/describe-cloud-compute/5-define-cloud-models"),
 ("Shared responsibility in the cloud (responsibility matrix)", L + "azure/security/fundamentals/shared-responsibility"),
 ("What is Azure Resource Manager? (every request goes through it; four scope levels; resource groups)", L + "azure/azure-resource-manager/management/overview"),
 ("What are Azure availability zones?", L + "azure/reliability/availability-zones-overview"),
 ("Azure region pairs and nonpaired regions", L + "azure/reliability/regions-paired"),
 ("Management groups overview (six levels, root group, inheritance)", L + "azure/governance/management-groups/overview"),
 ("Azure for AWS professionals (subscriptions similar to AWS accounts; service map)", L + "azure/architecture/aws-professional/"),
 ("Compare AWS and Azure compute services", L + "azure/architecture/aws-professional/compute"),
 ("Compare AWS and Azure networking (subnets span zones, NSGs, VPN, ExpressRoute, DNS)", L + "azure/architecture/aws-professional/networking"),
 ("Compare storage on Azure and AWS (Blob, Files, tiers, Data Box, File Sync)", L + "azure/architecture/aws-professional/storage"),
 ("Network security groups overview (priorities, default rules, stateful)", L + "azure/virtual-network/network-security-groups-overview"),
 ("Azure Storage data redundancy (LRS, ZRS, GRS, GZRS, RA-)", L + "azure/storage/common/storage-redundancy"),
 ("What is Azure RBAC? (principal, role, scope; additive)", L + "azure/role-based-access-control/overview"),
 ("Microsoft Entra Conditional Access overview (if-then policies, P1 license)", L + "entra/identity/conditional-access/overview"),
 ("Zero Trust overview (verify explicitly, least privilege, assume compromise)", L + "security/zero-trust/zero-trust-overview"),
 ("Microsoft Defender for Cloud overview (CNAPP, secure score, multicloud)", L + "azure/defender-for-cloud/defender-for-cloud-introduction"),
 ("Lock your resources (CanNotDelete / ReadOnly, inheritance)", L + "azure/azure-resource-manager/management/lock-resources"),
 ("Learn about Microsoft Purview", L + "purview/purview"),
 ("What is Bicep? (compiles to an ARM template)", L + "azure/azure-resource-manager/bicep/overview"),
 ("Azure Arc overview", L + "azure/azure-arc/overview"),
 ("What is Azure Service Health? (status, service health, resource health)", L + "azure/service-health/overview"),
 ("Describe cost management in Azure module (pricing calculator, Cost Management, tags, Reservations, savings plans, Spot)", L + "training/modules/describe-cost-management-azure/"),
 ("Azure free services page (12 months for new customers, 65+ always free, Azure for Students $100 mention)", "https://azure.microsoft.com/en-us/pricing/free-services"),
]
COURSE = {
 "title": "Azure Golf Course: Cloud Fundamentals",
 "research": {"outline": "skills measured as of July 20, 2026", "checked": "2026-12-15",
              "sources": [{"label": "VERIFIED", "note": n, "url": u} for n, u in SOURCES]},
 "unverified_notes": [
  "AZ-900 exam price: the official page says only that it depends on the country where the exam is proctored. No number shown.",
  "The free account's exact credit amount, and whether a card or phone check is needed, were not shown on the page read.",
  "Azure for Students eligibility rules, and whether Microsoft Learn sandboxes are currently available, were not checked.",
  "Sovereign region examples (Azure Government, Azure operated by 21Vianet), the exact definition of a region, availability sets, and the list of what a VM needs are general knowledge.",
  "One-line summaries of the Owner, Contributor and Reader roles were not read on the built-in roles page.",
  "Definitions of SSO, MFA, passwordless and external identities, plus the defense-in-depth layer list, are general knowledge.",
  "The list of cost factors, plus the AzCopy, Storage Explorer, Azure Migrate, SQL Database and Cosmos DB descriptions, were not read on a page for this course.",
  "Whether the old TCO calculator still exists was not checked; it is simply absent from the July 2026 outline."],
 "modules": [M1, M2, M3, M4, M5, M6, M7, M8],
 "checklist": CHECKLIST}

def act(match, order, fill, mt="Match the terms", ot="Put it in order", op="Put these in the right order"):
    return {"match": {"title": mt, "intro": "Tap a term, then tap its meaning.", "pairs": match},
            "order": {"title": ot, "prompt": op, "steps": order},
            "fill": {"title": "Fill in the blanks", "items": [{"before": b, "answer": a, "after": f, "hint": h} for b, a, f, h in fill]}}

ACT = {
 "1": act([["IaaS", "rent VMs; you manage the OS"], ["PaaS", "bring your code; Microsoft manages the OS"], ["SaaS", "use a finished app"], ["CapEx", "a big upfront spend on things you own"], ["OpEx", "paying over time for services"], ["Hybrid cloud", "public and private clouds connected"]],
          ["On-premises: you look after everything", "IaaS: Microsoft takes the physical layer", "PaaS: Microsoft also takes the operating system", "SaaS: you mostly look after data, settings and users"],
          [("Cloud computing is mostly", "OpEx", "rather than CapEx.", "4 letters"), ("Your data and", "identities", "are always your job.", "plural"), ("Code that runs only when an event happens is called", "serverless", "computing.", "one word")],
          ot="Who looks after more?", op="From you doing the most work to you doing the least"),
 "2": act([["Region", "a geographic area with datacenters"], ["Availability zone", "separate datacenters inside a region"], ["Resource group", "container for related resources"], ["Subscription", "billing and access boundary"], ["Management group", "rules for many subscriptions"], ["Region pair", "two regions linked, usually in one geography"]],
          ["Management group", "Subscription", "Resource group", "Resource"],
          [("A resource that uses two or more", "zones", "can survive one zone outage.", "plural"), ("Microsoft says a subscription is similar to an AWS", "account", "in many ways.", "one word"), ("Every create or change request goes through Azure Resource", "Manager", "(ARM).", "one word")],
          ot="The ladder", op="From biggest to smallest"),
 "3": act([["Virtual machine", "full OS control, you patch it"], ["Scale set", "identical VMs that autoscale"], ["Container Instances", "run a container on demand"], ["AKS", "Kubernetes runs many containers"], ["Functions", "code on events, pay per run"], ["App Service", "managed web apps and APIs"]],
          ["Virtual machines (most control)", "Containers", "App Service", "Functions (least to manage)"],
          [("A VM's operating system lives on a managed", "disk", "resource.", "one word"), ("Azure Virtual", "Desktop", "gives staff a Windows desktop in the cloud.", "one word"), ("Many containers are orchestrated by", "Kubernetes", "in AKS.", "starts with K")],
          ot="From most control to least", op="Order the compute options from most control to least"),
 "4": act([["VNet", "your private network in Azure"], ["Subnet", "a slice of the VNet's address range"], ["NSG", "allow/deny traffic rules"], ["Peering", "joins two VNets"], ["VPN Gateway", "encrypted tunnel over the internet"], ["ExpressRoute", "private line, not the internet"]],
          ["A packet arrives at the subnet", "Azure sorts the NSG rules by priority number, lowest first", "It checks the first rule", "If the rule matches, its action (allow or deny) is used", "If not, it moves to the next rule, ending at the default rules"],
          [("NSG priorities run from 100 to", "4096", "(lowest number first).", "a number"), ("DenyAllInbound, the default rule that blocks the internet, has priority", "65500", "(checked last).", "a number"), ("Peering is not", "transitive" , "so A-B plus B-C does not give A-C.", "one word")],
          ot="How an NSG decides", op="Put the steps of NSG processing in order"),
 "5": act([["Blob Storage", "any file; object storage like S3"], ["Azure Files", "shared folders over SMB or NFS"], ["Archive tier", "offline; hours to rehydrate"], ["LRS", "copies in one datacenter"], ["ZRS", "copies across zones"], ["GZRS", "zones plus a second region"]],
          ["LRS: one datacenter", "ZRS: three or more zones", "GRS: a second region too", "GZRS: zones plus a second region"],
          [("To read the second region during an outage, choose the read", "access", "version (RA-GRS).", "one word"), ("The cool tier has a minimum of", "30", "days.", "a number"), ("Microsoft ships a Data", "Box", "device for huge data moves.", "one word")],
          ot="More places, more protection", op="Order from least spread out to most spread out"),
 "6": act([["Entra ID", "cloud identity: users, groups, sign-in"], ["MFA", "two or more proofs of identity"], ["Conditional Access", "if-then sign-in rules"], ["RBAC", "role + principal + scope"], ["Least privilege", "only what's needed, only while needed"], ["Defender for Cloud", "posture checks and secure score"]],
          ["Management group", "Subscription", "Resource group", "Resource"],
          [("A role assigned at a subscription flows", "down", "to everything inside it.", "one word"), ("'Assume compromise' used to be called assume", "breach", "in older guides.", "one word"), ("The role that can only look is", "Reader", "(view only).", "one word")],
          ot="Where roles flow", op="Order the RBAC scopes from widest to narrowest"),
 "7": act([["Pricing calculator", "estimate costs before building"], ["Cost Management", "track spending and budgets"], ["Tag", "name=value label on a resource"], ["Azure Policy", "rules resources must follow"], ["Resource lock", "blocks delete or change"], ["Azure Advisor", "best-practice recommendations"]],
          ["Estimate with the pricing calculator", "Build the resources, with tags", "Track spending in Cost Management", "Act on Advisor tips to save money"],
          [("Bicep compiles into an", "ARM", "template.", "3 letters"), ("A CanNotDelete lock is called", "Delete", "in the portal.", "one word"), ("Resource Health is part of Azure Service", "Health", "(the umbrella service).", "one word")],
          ot="The cost loop", op="Put the cost-control steps in order"),
 "8": act([["EC2", "Azure Virtual Machines"], ["S3", "Blob Storage"], ["Lambda", "Azure Functions"], ["VPC", "Virtual Network"], ["Direct Connect", "ExpressRoute"], ["CloudWatch", "Azure Monitor"]],
          ["Finish this course", "Take Microsoft's free practice assessment", "Review the areas you missed", "Decide if paying for the exam helps you"],
          [("You need a score of", "700", "to pass AZ-900.", "a number"), ("The AZ-900 exam lasts", "45", "minutes.", "a number"), ("An AWS account is most like an Azure", "subscription", "(Microsoft's comparison).", "one word")],
          ot="A smart exam plan", op="Put the steps in a sensible order"),
}
