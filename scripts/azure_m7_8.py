# Azure golf course: modules 7-8 (cost, governance, tools; Azure vs AWS and the exam).
V, N = "VERIFIED", "NOT CONFIRMED"
MAP = [["Account", "Subscription"], ["Organizations", "Management groups"], ["EC2", "Virtual Machines"], ["Auto Scaling", "VM Scale Sets (or App Service autoscale)"],
       ["Lambda", "Functions"], ["Elastic Beanstalk", "App Service"], ["ECS", "Container Apps"], ["EKS", "Kubernetes Service (AKS)"], ["S3", "Blob Storage"],
       ["EBS", "Managed disks"], ["EFS", "Azure Files"], ["S3 Glacier Flexible / Deep Archive", "Blob archive tier"], ["VPC", "Virtual Network"],
       ["Security groups", "Network security groups"], ["VPC Peering", "Virtual network peering"], ["Site-to-Site VPN", "VPN Gateway"], ["Direct Connect", "ExpressRoute"],
       ["Route 53", "Azure DNS + Traffic Manager"], ["Network Load Balancer", "Load Balancer"], ["Application Load Balancer", "Application Gateway"], ["CloudFront", "Front Door"],
       ["IAM", "Entra ID + Azure RBAC"], ["CloudWatch", "Azure Monitor"], ["CloudTrail", "Activity log"], ["Trusted Advisor", "Advisor"], ["Config", "Azure Policy"],
       ["CloudFormation", "Resource Manager / Bicep"], ["Cost Explorer", "Cost Management"], ["Management Console", "Azure portal"]]

M7 = {"id": 7, "title": "Cost, rules and tools", "minutes": 30, "area": "Describe Azure management and governance",
 "goals": ["Name what changes an Azure bill and use a cost estimate", "Use tags to group costs", "Explain Azure Policy, resource locks and Microsoft Purview", "Pick a management tool: portal, Cloud Shell, CLI, PowerShell, ARM/Bicep, Arc", "Explain Advisor, Service Health and Azure Monitor"],
 "lesson": [
  {"heading": "What changes the bill", "label": N, "text": "Your bill depends on the resource type and size, how much and how long you use it, the region, data leaving Azure over the network, and your subscription type or discounts. The Microsoft Learn cost module also covers ways to save: Reservations and savings plans (commit to steady use for a lower rate) and Spot pricing (cheap spare capacity that can be taken back). The factor list here is general knowledge; the savings options are named on the Learn module page (VERIFIED).",
   "golf": "Green fees change with the course, the time of day and how many holes you play. Cloud prices change the same way: which service, where, and how long."},
  {"heading": "Pricing calculator, Cost Management and tags", "label": V, "text": "The Azure pricing calculator estimates costs before you build anything. Microsoft Cost Management helps you understand the bill, monitor and control spending, and set budgets. Tags are name=value labels on resources, like env=prod or team=web, used to group and report costs. Note: the July 2026 AZ-900 outline lists the pricing calculator only; older study guides also listed a total cost of ownership (TCO) calculator, which is not in the current outline.",
   "terms": [["Tag", "a name=value label on a resource"], ["Budget", "a spending limit that sends alerts"]]},
  {"heading": "Governance: Policy, locks, Purview", "label": V, "text": "Azure Policy sets rules that resources must follow, like 'only these regions' or 'every resource needs a cost-center tag', and it can report or fix resources that break them. A rule set on a management group flows to every subscription below. Resource locks stop accidents: a Delete lock (CanNotDelete) allows changes but blocks deleting; a Read-only lock (ReadOnly) blocks changes and deletes. Locks apply to everyone, even owners, and child resources inherit them. Microsoft Purview helps an organization govern, protect and manage its data wherever it lives.",
   "fig": ["row", [["Azure Policy", "rules resources|must follow", "#9BE15D"], ["Resource lock", "stop delete|or change", "#FF5A5F"], ["Purview", "govern and|protect data", "#E8CF9C"]]],
   "golf": "Policy is the course rulebook that applies to every player. A lock is the 'do not touch' sign on the green the greenkeeper just finished."},
  {"heading": "Tools to manage Azure", "label": V, "text": "The Azure portal is the website for building and managing resources by clicking. Azure Cloud Shell is a browser-based shell where you choose Bash or PowerShell. Azure CLI (commands like az vm create) and Azure PowerShell let you script tasks. Infrastructure as code (IaC) means describing resources in files: ARM templates are JSON, and Bicep is Azure's simpler IaC language that compiles into an ARM template. Azure Arc brings servers, Kubernetes clusters and databases outside Azure, on-premises or in other clouds, under Azure management.",
   "fig": ["row", [["Portal", "click", "#AEB8C2"], ["CLI / PowerShell", "type commands", "#E8CF9C"], ["Bicep / ARM", "describe in files|(IaC)", "#9BE15D"], ["Resource Manager", "one front door|for all", "#FF5A5F"]]]},
  {"heading": "Watching your course: monitoring", "label": V, "text": "Azure Advisor gives recommendations on reliability, security, cost, operations and performance. Azure Service Health combines Azure status (the worldwide outage page), Service Health (issues and maintenance for the services and regions you use) and Resource Health (one specific resource, like your VM). Azure Monitor collects and analyzes data from Azure and on-premises systems; it includes Log Analytics for querying logs, alerts that notify you, and Application Insights for watching app performance."}],
 "widget": {"type": "costest", "title": "Practice cost estimator with tags", "intro": "Move the sliders and see how the monthly estimate and the cost per tag change. Then try shutting dev VMs off at night.",
  "data": {"lines": [{"name": "Web VMs", "qty": 2, "max": 6, "price": 0.1, "unit": "hour", "unitLabel": "VMs", "tag": "prod"},
                     {"name": "Test VMs", "qty": 2, "max": 6, "price": 0.1, "unit": "hour", "unitLabel": "VMs", "tag": "dev"},
                     {"name": "Blob storage", "qty": 500, "max": 2000, "price": 0.02, "unit": "GB", "unitLabel": "GB", "tag": "prod"}],
   "tip": "Tags let you see that dev costs as much as prod here. Turning dev off at night is a classic saving. In real Azure you would estimate with the pricing calculator and track with Cost Management."}},
 "scenario": {"title": "The surprise bill", "setup": "The golf club's first Azure bill is higher than expected. Nobody knows which team caused it.",
  "steps": [
   {"situation": "How do you find out which team's resources cost the most?", "options": [
    {"text": "Tag resources (team=..., env=...) and group costs by tag in Cost Management.", "best": True, "feedback": "Tags plus Cost Management show spending by team or environment."},
    {"text": "Guess from the resource names.", "best": False, "feedback": "Guessing doesn't scale. Tags make it measurable."},
    {"text": "Delete the newest resources.", "best": False, "feedback": "You might delete something important. Measure first."}]},
   {"situation": "The club wants to make sure nobody can ever create resources outside the US.", "options": [
    {"text": "Assign an Azure Policy of allowed locations at the management group or subscription.", "best": True, "feedback": "Policy enforces rules on every resource below where it's assigned."},
    {"text": "Put a Read-only lock on the subscription.", "best": False, "feedback": "That would stop all changes, not just the wrong regions."},
    {"text": "Send everyone an email.", "best": False, "feedback": "Emails are reminders; Policy is enforcement."}]},
   {"situation": "The production database must never be deleted by accident, but admins still change settings.", "options": [
    {"text": "Add a Delete (CanNotDelete) lock.", "best": True, "feedback": "Changes are allowed; deletion is blocked, even for owners, until the lock is removed."},
    {"text": "Add a Read-only lock.", "best": False, "feedback": "Read-only would also block the settings changes the admins need."},
    {"text": "Give everyone Reader.", "best": False, "feedback": "Then the admins couldn't do their jobs either."}]}]},
 "quiz": [
  {"q": "Which tool estimates Azure costs before you build anything?", "options": ["Azure pricing calculator", "Azure Service Health", "Resource locks", "Azure Arc"], "answer": 0, "why": "The pricing calculator estimates costs ahead of time."},
  {"q": "Which lock lets admins change a resource but not delete it?", "options": ["Read-only (ReadOnly)", "There is no such lock", "Delete (CanNotDelete)", "Policy lock"], "answer": 2, "why": "CanNotDelete (Delete in the portal) blocks deletion only."},
  {"q": "Bicep files are compiled into what before deployment?", "options": ["PowerShell scripts", "An ARM template (JSON)", "A container image", "A Python file"], "answer": 1, "why": "Bicep compiles into an Azure Resource Manager JSON template."},
  {"q": "Which part of Service Health tells you about ONE specific resource, like your VM?", "options": ["Azure status", "Azure Advisor", "Cost Management", "Resource Health"], "answer": 3, "why": "Resource Health covers individual resources; Azure status is the global view."}],
 "recap": {"points": ["Bills depend on service, size, time used, region and data leaving Azure.", "Pricing calculator = estimate; Cost Management = track and budget; tags = group costs.", "Policy = enforce rules; locks = stop deletes or changes; Purview = govern data.", "Tools: portal, Cloud Shell, CLI, PowerShell, ARM/Bicep (IaC), Arc for outside resources.", "Advisor recommends; Service Health reports outages; Monitor collects, alerts and analyzes."],
  "terms": [["IaC", "infrastructure as code: resources described in files"], ["Bicep", "Azure's IaC language"], ["Policy", "a rule resources must follow"], ["Lock", "blocks delete or change, for everyone"]],
  "golf": "Rulebook for everyone (Policy), 'keep off' signs (locks), a scorecard per player (tags), and a course marshal who warns you early (Monitor and Advisor)."}}

M8 = {"id": 8, "title": "Azure vs AWS, and is AZ-900 worth it?", "minutes": 20, "area": "Review: all three AZ-900 domains",
 "goals": ["Translate common AWS service names into Azure names", "Spot the real differences, like subnets and Route 53", "Know the verified AZ-900 exam facts and what is not confirmed", "Plan free, safe next steps"],
 "lesson": [
  {"heading": "Same ideas, different names", "label": V, "text": "Your uncle's order, AWS first then Azure, works well because the clouds share most ideas: VMs, object storage, private networks, identity and monitoring. Microsoft itself says the capabilities are similar but often organized differently, and that not every service has an exact match. So learn the idea once, then learn each cloud's name for it."},
  {"heading": "AWS to Azure name table", "label": V, "text": "These pairs come from Microsoft's 'Azure for AWS professionals' comparison pages. They are close matches, not perfect copies.",
   "table": {"head": ["AWS", "Azure"], "rows": MAP}},
  {"heading": "Differences that matter", "label": V, "text": "Azure subnets span all availability zones in a region, while each AWS subnet sits in one zone. Route 53 does two jobs that Azure splits between Azure DNS (names) and Traffic Manager (DNS-based routing). AWS Elastic Load Balancing maps to two Azure services: Load Balancer (layer 4) and Application Gateway (layer 7). AWS IAM maps to Microsoft Entra ID for identities plus Azure RBAC for permissions. And Azure adds resource groups as a container for every resource."},
  {"heading": "AZ-900 facts", "label": V, "text": "AZ-900 is Microsoft's beginner exam for the Azure Fundamentals certification, with three areas: cloud concepts (25-30%), architecture and services (35-40%), and management and governance (30-35%), as of July 20, 2026. Official page facts: 45 minutes, proctored, a score of 700 or more to pass, and a retake allowed 24 hours after a first failed try. Students can schedule through Certiport, and passing may be eligible for ACE college credit. There is a free practice assessment and an exam sandbox demo. Price: the page only says it is based on the country where you take the exam, so the exact price is NOT CONFIRMED here."},
  {"heading": "Is it worth it for you?", "label": N, "text": "Honest opinion, not a fact: the knowledge is worth more than the badge. For an AI engineer path, cloud skills matter because models get trained and served in the cloud. If your uncle's plan is AWS first, a fair path is: finish this course, take Microsoft's free practice assessment, and only pay for the exam if you score well, a school or employer pays, or a job post asks for it. Pair it with real projects on GitHub, which employers look at more than a beginner badge."},
  {"heading": "Free practice later (optional, your choice)", "label": V, "text": "This course never needs an account. If you want real practice later: Microsoft Learn's practice assessment is free. Azure's free account gives 12 months of free amounts of popular services to new customers only, plus 65+ always-free services, and Learn says you can try Azure free for up to 30 days. The page mentions a $100 credit for Azure for Students; eligibility and the exact free-account credit are NOT CONFIRMED here. Before any signup, read the terms yourself, set a budget alert, and delete resource groups after each lab."}],
 "widget": {"type": "namematch", "title": "AWS → Azure name cards", "intro": "You will learn AWS first, so this is the translation drill. Pick the closest Azure service.",
  "data": {"pairs": [
    {"aws": "EC2", "az": "Azure Virtual Machines", "wrong": ["Azure Functions", "Blob Storage", "Azure Monitor"], "note": "Both are on-demand VMs billed per second."},
    {"aws": "S3", "az": "Blob Storage", "wrong": ["Azure Files", "Managed disks", "Azure DNS"], "note": "Both are object storage."},
    {"aws": "Lambda", "az": "Azure Functions", "wrong": ["App Service", "Virtual Machines", "Azure Arc"], "note": "Serverless, event-driven code."},
    {"aws": "VPC", "az": "Virtual Network", "wrong": ["ExpressRoute", "Resource group", "Front Door"], "note": "An isolated private network; Azure subnets span zones."},
    {"aws": "Security groups", "az": "Network security groups", "wrong": ["Azure Policy", "Resource locks", "Defender for Cloud"], "note": "Allow/deny traffic filters."},
    {"aws": "Direct Connect", "az": "ExpressRoute", "wrong": ["VPN Gateway", "Peering", "Traffic Manager"], "note": "Dedicated private connection, not over the internet."},
    {"aws": "Route 53", "az": "Azure DNS + Traffic Manager", "wrong": ["Load Balancer", "Front Door only", "Virtual Network"], "note": "Azure splits names (DNS) and DNS-based routing (Traffic Manager)."},
    {"aws": "IAM", "az": "Entra ID + Azure RBAC", "wrong": ["Azure Policy", "Key Vault", "Purview"], "note": "Identities in Entra ID, permissions with RBAC."},
    {"aws": "CloudFormation", "az": "Resource Manager / Bicep", "wrong": ["Azure Monitor", "Cost Management", "Azure Arc"], "note": "Infrastructure as code."},
    {"aws": "CloudWatch", "az": "Azure Monitor", "wrong": ["Azure Advisor", "Activity log only", "Service Health"], "note": "Collect, analyze and alert on telemetry."},
    {"aws": "Account", "az": "Subscription", "wrong": ["Resource group", "Tenant root group", "Region"], "note": "Microsoft: subscriptions are similar to AWS accounts."},
    {"aws": "Organizations", "az": "Management groups", "wrong": ["Resource groups", "Tags", "Availability zones"], "note": "Organize many subscriptions/accounts."}],
   "source": "All pairs from Microsoft Learn, Azure for AWS professionals (VERIFIED)."}},
 "scenario": {"title": "Talking to your uncle", "setup": "Your uncle, who works in IT, asks what you learned. He uses AWS at work.",
  "steps": [
   {"situation": "He asks: 'So what's a VNet?'", "options": [
    {"text": "Azure's version of a VPC: an isolated private network, but Azure subnets span all zones in a region.", "best": True, "feedback": "Exactly the verified comparison, with the key difference."},
    {"text": "A kind of VM.", "best": False, "feedback": "A VNet is a network, not a computer."},
    {"text": "Azure's name for S3.", "best": False, "feedback": "S3 maps to Blob Storage."}]},
   {"situation": "He asks: 'What does the AZ-900 cost?'", "options": [
    {"text": "The official page says the price depends on the country, so I'll check the price when I schedule.", "best": True, "feedback": "Honest: the number isn't on the page we read, so it is NOT CONFIRMED."},
    {"text": "Say a number you saw in a video.", "best": False, "feedback": "Prices change and differ by country. Don't repeat an unverified number."},
    {"text": "It's free for everyone.", "best": False, "feedback": "The practice assessment is free; the exam itself has a price."}]},
   {"situation": "He says 'cloud network is king.' Which skill from this course backs that up best?", "options": [
    {"text": "Designing subnets and NSG rules, and knowing VPN vs ExpressRoute.", "best": True, "feedback": "Networking is how everything else in the cloud is reached and protected."},
    {"text": "Memorizing exam percentages.", "best": False, "feedback": "Useful for the exam, not the core skill."},
    {"text": "Knowing the portal's colours.", "best": False, "feedback": "Tools change; network design lasts."}]}]},
 "quiz": [
  {"q": "Which Azure service is Microsoft's match for AWS Lambda?", "options": ["App Service", "Azure Functions", "Virtual Machines", "Azure Arc"], "answer": 1, "why": "Both are serverless, event-driven code."},
  {"q": "Route 53's jobs are split in Azure between...", "options": ["Azure DNS and Traffic Manager", "Load Balancer and NSGs", "Blob and Files", "Policy and locks"], "answer": 0, "why": "Azure DNS manages names; Traffic Manager does DNS-based routing."},
  {"q": "According to the official page, what score do you need to pass AZ-900?", "options": ["500", "600", "800", "700 or greater"], "answer": 3, "why": "A score of 700 or greater is required to pass."},
  {"q": "Which statement about the AZ-900 price is honest, based on the official page?", "options": ["It is always $99", "It is free", "It depends on the country where the exam is proctored", "It is included with every free account"], "answer": 2, "why": "The page says the price is based on the country or region where you take the exam."}],
 "recap": {"points": ["Same cloud ideas, different names. Learn the idea, then the name.", "Big differences: Azure subnets span zones; Route 53 = DNS + Traffic Manager; IAM = Entra ID + RBAC.", "AZ-900: 45 minutes, 700 to pass, three areas (July 20, 2026 outline). Price depends on the country.", "Free practice assessment first; pay for the exam only when it helps you.", "Any free account is optional and your decision; read the terms and set a budget alert."],
  "terms": [["AZ-900", "Microsoft Azure Fundamentals exam"], ["Practice assessment", "Microsoft's free practice test"], ["Certiport", "exam scheduling for students and educators"]],
  "golf": "You learned one course's layout (Azure). The next course (AWS) has the same kind of holes, just with different names on the signs."}}

CHECKLIST = {"title": "Before you call yourself Azure-ready", "intro": "Tick each one you can do without looking. Your ticks save to your account.", "items": [
 "Explain shared responsibility for IaaS, PaaS and SaaS in one minute",
 "Say why the cloud is OpEx, using the buy-vs-rent clubs example",
 "Draw management group > subscription > resource group > resource",
 "Explain why copies in two or more availability zones survive a zone outage",
 "Pick VM, App Service, container or Function for a task and say why",
 "Design a VNet with two subnets and write NSG rules that pass all 5 test packets",
 "Explain VPN Gateway vs ExpressRoute and why peering isn't transitive",
 "Choose LRS, ZRS, GRS or GZRS for a given disaster",
 "Explain an RBAC assignment: who, which role, at which scope",
 "Name Policy vs locks vs tags, and Advisor vs Service Health vs Monitor",
 "Translate 10 AWS service names into Azure names",
 "Score well on Microsoft's free AZ-900 practice assessment (optional)"]}
