# Azure golf course: modules 3-4 (compute; networking, the deep one).
V, N = "VERIFIED", "NOT CONFIRMED"

M3 = {"id": 3, "title": "Compute: pick the right club", "minutes": 30, "area": "Describe Azure architecture and services: compute",
 "goals": ["Compare virtual machines, containers and functions", "Describe VM Scale Sets, availability sets and Azure Virtual Desktop", "List what a VM needs to run", "Choose a hosting option: App Service, containers or VMs"],
 "lesson": [
  {"heading": "Virtual machines (IaaS)", "label": V, "text": "Azure Virtual Machines give you a full computer in the cloud with the operating system you choose. You control everything inside it, so you also patch and look after it. On-demand VMs bill per second used, and you can change the size as your needs change. Use a VM when you need full control, or for old software that expects a normal server.",
   "golf": "A VM is the full bag of clubs: it can play any shot, but you carry it, clean it and look after it."},
  {"heading": "Many VMs: scale sets, availability sets, desktops", "label": V, "text": "Virtual Machine Scale Sets deploy and manage a group of identical VMs, and the number can grow or shrink automatically. Azure Virtual Desktop gives users Windows desktops and apps that run in Azure, reachable from many devices. Availability sets spread VMs across separate hardware inside a datacenter so one failure or update doesn't stop them all (this last description is NOT CONFIRMED on a page read for this course)."},
  {"heading": "What a VM needs", "label": N, "text": "A VM is never alone. It needs a virtual network and subnet to talk on, a network interface (NIC) to plug into that subnet, and a managed disk that holds the operating system. Most VMs also get a network security group, and a public IP address only if people must reach it from the internet. These parts are separate Azure resources, which is why deleting a VM can leave its disk and IP behind unless you delete the resource group.",
   "fig": ["row", [["VM", "size: CPU + RAM", "#9BE15D"], ["Disk", "managed disk|holds the OS", "#E8CF9C"], ["NIC", "plugs into a|subnet", "#AEB8C2"], ["VNet", "the private|network", "#FF5A5F"]]]},
  {"heading": "Containers", "label": V, "text": "A container packs an app with everything it needs, so it runs the same anywhere, and it starts much faster than a VM. Azure Container Instances runs containers on demand without servers to manage. Azure Kubernetes Service (AKS) runs many containers together using Kubernetes, an orchestrator that restarts and scales them. Azure Container Apps is a managed container platform with built-in scaling."},
  {"heading": "Functions (serverless) and App Service (PaaS)", "label": V, "text": "Azure Functions runs small pieces of code when an event happens, like a file upload or a timer, with pay-per-execution pricing and automatic scaling. Azure App Service is a managed platform for web apps and APIs in common languages such as .NET, Java, Node.js and Python; Microsoft handles the servers, load balancing and autoscaling. So for hosting a web app you can choose App Service, containers, or VMs, from least to most work for you.",
   "fig": ["row", [["VMs", "most control|most work", "#E8CF9C"], ["Containers", "packaged apps|fast start", "#AEB8C2"], ["App Service", "web apps|managed", "#9BE15D"], ["Functions", "code on events|pay per run", "#FF5A5F"]]],
   "golf": "Choosing compute is choosing a club: the driver for distance, the putter for the last few feet. No single club is best for every shot."}],
 "widget": {"type": "clubpicker", "title": "Pick the right club", "intro": "Each shot is a real task. Tap the Azure service that fits best.",
  "data": {"clubs": [
    {"id": "vm", "name": "Virtual Machines", "tip": "full OS control"}, {"id": "vmss", "name": "VM Scale Sets", "tip": "identical VMs that autoscale"},
    {"id": "app", "name": "App Service", "tip": "managed web apps and APIs"}, {"id": "aci", "name": "Container Instances", "tip": "run a container on demand"},
    {"id": "aks", "name": "Kubernetes Service (AKS)", "tip": "orchestrate many containers"}, {"id": "func", "name": "Functions", "tip": "code that runs on events"},
    {"id": "avd", "name": "Virtual Desktop", "tip": "Windows desktops in the cloud"}],
   "shots": [
    {"task": "An old accounting program needs a full Windows Server you can change settings on.", "best": "vm", "why": "Only a VM gives full control of the operating system."},
    {"task": "Resize every photo the moment it is uploaded. Each job runs for two seconds.", "best": "func", "why": "Short, event-triggered code is exactly what Functions does, and you pay per run."},
    {"task": "Host the club's website and booking API without managing servers.", "best": "app", "why": "App Service is managed hosting for web apps and APIs."},
    {"task": "Quickly run one container for a test, with no cluster to set up.", "best": "aci", "why": "Container Instances runs single containers on demand."},
    {"task": "Run 30 microservices in containers that must restart and scale automatically.", "best": "aks", "why": "Many containers that need orchestration is a Kubernetes job, so AKS."},
    {"task": "The shop needs between 2 and 20 identical VMs depending on traffic.", "best": "vmss", "why": "Scale sets manage identical VMs and change the count automatically."},
    {"task": "Ten remote staff need a Windows desktop they can reach from home laptops.", "best": "avd", "why": "Azure Virtual Desktop delivers desktops and apps from Azure."}],
   "source": "Mappings from Microsoft Learn: Compare AWS and Azure compute services (VERIFIED)."}},
 "scenario": {"title": "The tournament scoreboard", "setup": "A local golf tournament needs a live scoreboard website for one weekend a year, plus a script that emails results when a round is entered.",
  "steps": [
   {"situation": "Where should the scoreboard website run?", "options": [
    {"text": "Azure App Service, scaled up for the weekend.", "best": True, "feedback": "Managed web hosting with autoscale and no servers to patch."},
    {"text": "A VM that runs all year.", "best": False, "feedback": "Paying all year for a weekend event, and patching it yourself."},
    {"text": "Azure Virtual Desktop.", "best": False, "feedback": "That delivers desktops to people, not websites."}]},
   {"situation": "The 'email results when a round is entered' job runs a few seconds each time.", "options": [
    {"text": "Azure Functions, triggered by the new score.", "best": True, "feedback": "Event-driven, short, pay per execution."},
    {"text": "A Kubernetes cluster.", "best": False, "feedback": "Far too much setup for one small job."},
    {"text": "A scale set of 10 VMs.", "best": False, "feedback": "VMs sit idle most of the time and cost more."}]},
   {"situation": "Next year the organizer wants to move an old Windows program that needs full OS access.", "options": [
    {"text": "An Azure VM, because it needs full control of the operating system.", "best": True, "feedback": "IaaS VMs are the right club for software that expects a whole server."},
    {"text": "Azure Functions.", "best": False, "feedback": "Functions run small pieces of code, not whole Windows programs."},
    {"text": "App Service.", "best": False, "feedback": "App Service hosts web apps; it doesn't give you the whole OS."}]}]},
 "quiz": [
  {"q": "Which service runs small pieces of code only when an event happens?", "options": ["Azure Virtual Machines", "Azure Virtual Desktop", "Azure Functions", "Azure DNS"], "answer": 2, "why": "Functions is serverless and event-driven."},
  {"q": "You need identical VMs whose number grows and shrinks automatically. What do you use?", "options": ["Virtual Machine Scale Sets", "A resource lock", "Azure Policy", "Blob Storage"], "answer": 0, "why": "Scale sets manage identical VMs and can autoscale."},
  {"q": "Which compute option gives you the MOST control and the MOST work?", "options": ["Functions", "App Service", "SaaS", "Virtual machines"], "answer": 3, "why": "With IaaS VMs you manage the OS and everything above it."},
  {"q": "What orchestrates many containers using Kubernetes?", "options": ["Azure Container Instances", "Azure Kubernetes Service (AKS)", "Azure Files", "Azure Advisor"], "answer": 1, "why": "AKS runs Kubernetes, which orchestrates containers."}],
 "recap": {"points": ["VMs = full control, full responsibility (IaaS).", "Scale sets = identical VMs that autoscale.", "Containers: Container Instances (simple), AKS (orchestrated), Container Apps (managed).", "Functions = serverless code on events; App Service = managed web apps (PaaS).", "A VM also needs a disk, a NIC and a virtual network."],
  "terms": [["Container", "an app packed with everything it needs"], ["Kubernetes", "software that runs and heals many containers"], ["Autoscale", "adding or removing capacity automatically"]],
  "golf": "Driver, irons, putter: VMs, containers, Functions. Good players pick the club for the shot, not their favourite club."}}

M4 = {"id": 4, "title": "Networking: the cart paths", "minutes": 40, "area": "Describe Azure architecture and services: networking",
 "goals": ["Explain a virtual network, address space and subnets", "Read and order NSG rules by priority", "Compare VPN Gateway and ExpressRoute", "Explain peering, Azure DNS, load balancing, public and private endpoints"],
 "lesson": [
  {"heading": "Virtual network (VNet)", "label": V, "text": "An Azure virtual network is your own isolated, private network in the cloud. You choose its address space, a range of private IP addresses such as 10.0.0.0/16, and you create subnets inside it. Resources in a VNet, like VMs, use it to talk to each other, to the internet, and to your offices. Microsoft compares it to an AWS VPC.",
   "terms": [["IP address", "a device's number on a network, like 10.0.1.4"], ["Address space", "the range of IPs a VNet may use, written in CIDR"], ["CIDR", "a short way to write a range: /16 is about 65,000 addresses, /24 is 256"]],
   "golf": "The VNet is the private course behind the gate. Only what you allow can drive in."},
  {"heading": "Subnets", "label": V, "text": "A subnet is a smaller slice of the VNet's address space, like 10.0.1.0/24 for web servers and 10.0.2.0/24 for databases. Splitting into subnets lets you apply different security rules to different jobs. One big difference from AWS: an Azure subnet is regional and spans all availability zones in the region, while an AWS subnet lives in a single availability zone.",
   "fig": ["nest", [["VNet 10.0.0.0/16", "#9BE15D"], ["Subnet web 10.0.1.0/24 + NSG", "#E8CF9C"], ["VM web-1, NIC 10.0.1.4", "#AEB8C2"]]]},
  {"heading": "Network security groups (NSGs)", "label": V, "text": "An NSG is a list of allow or deny rules for traffic in and out of a subnet or a single network interface. Each rule has a priority from 100 to 4096; lower numbers are checked first, and the first rule that matches wins. Every NSG also has default rules you can't delete: inbound traffic from inside the virtual network is allowed (65000), the Azure load balancer is allowed (65001), and everything else is denied (65500). NSGs are stateful, so replies to allowed traffic come back without an extra rule.",
   "table": {"head": ["Priority", "Rule", "Source", "Port", "Action"], "rows": [["100", "Allow-HTTPS", "Internet", "443", "Allow"], ["65000", "AllowVNetInBound", "VirtualNetwork", "any", "Allow"], ["65001", "AllowAzureLoadBalancerInBound", "AzureLoadBalancer", "any", "Allow"], ["65500", "DenyAllInbound", "Any", "any", "Deny"]]},
   "golf": "NSG rules are the marshal's checklist at the gate, read from the top. The first line that matches decides whether you drive in."},
  {"heading": "Connecting networks: peering, VPN, ExpressRoute", "label": V, "text": "Virtual network peering joins two VNets so they act like one, over Microsoft's private backbone; peering is not transitive, so A-B and B-C does not give A-C. Azure VPN Gateway connects your office network to Azure through an encrypted tunnel over the public internet. ExpressRoute is a dedicated private connection from your location to Microsoft that does not go over the internet. Microsoft maps these to AWS VPC peering, Site-to-Site VPN and Direct Connect.",
   "fig": ["row", [["Office", "your network", "#AEB8C2"], ["VPN Gateway", "encrypted tunnel|over internet", "#E8CF9C"], ["ExpressRoute", "private line|not internet", "#9BE15D"], ["Azure VNet", "your cloud|network", "#FF5A5F"]]]},
  {"heading": "DNS and load balancing", "label": V, "text": "Azure DNS hosts your domain names, turning a name like club.example.com into an IP address. Azure Load Balancer spreads network traffic (layer 4: TCP and UDP) across several VMs and moves traffic away from unhealthy ones. Application Gateway works at layer 7 (web requests) and can route by URL, with a web application firewall option. Traffic Manager routes users between regions using DNS.",
   "terms": [["Layer 4", "network level: addresses and ports"], ["Layer 7", "application level: web requests and URLs"]]},
  {"heading": "Public and private endpoints", "label": V, "text": "A public endpoint is an address reachable from the internet, like a storage account's public URL. A private endpoint gives a platform service, such as a storage account or database, a private IP address inside your VNet, so traffic stays on Microsoft's backbone network instead of the internet. Combined with NSGs and no public IPs on VMs, this keeps sensitive systems off the internet."}],
 "widget": {"type": "vnetbuilder", "title": "Build a virtual network and its NSG rules", "intro": "Your VNet has a web subnet and a database subnet, each with its own NSG. Add rules until all five test packets do what the goal says.",
  "data": {"vnet": {"name": "vnet-golfclub", "space": "10.0.0.0/16", "subnets": [{"name": "web", "cidr": "10.0.1.0/24", "what": "web servers (web-nsg)"}, {"name": "db", "cidr": "10.0.2.0/24", "what": "database (db-nsg)"}]},
   "sources": ["Internet", "web-subnet", "VirtualNetwork", "Any"], "ports": [[443, "HTTPS"], [80, "HTTP"], [22, "SSH"], [3389, "RDP"], [1433, "SQL"], ["any", "all ports"]],
   "packets": [{"from": "Internet", "to": "web", "port": 443, "want": "Allow"}, {"from": "Internet", "to": "web", "port": 3389, "want": "Deny"},
               {"from": "Internet", "to": "db", "port": 1433, "want": "Deny"}, {"from": "web-subnet", "to": "db", "port": 1433, "want": "Allow"}, {"from": "web-subnet", "to": "db", "port": 22, "want": "Deny"}],
   "win": "All five packets match: the website is reachable, remote desktop and the database are closed to the internet, and SSH from the web tier is blocked. Honest note: other ports from the web subnet still reach the database through the default AllowVNetInBound rule. A tighter design allows 1433 from web-subnet at priority 100, then denies VirtualNetwork on all ports at 200. Try it: the five packets still pass.",
   "hint": "Hints: inbound internet traffic is denied by default (rule 65500), and traffic inside the VNet is allowed by default (rule 65000). A rule with a lower number beats a default rule.",
   "source": "Rule numbers and default rules from Microsoft Learn: Network security groups overview (VERIFIED). Simplified: real NSGs also check outbound rules and IP ranges."}},
 "scenario": {"title": "Opening the club's member portal", "setup": "The club is putting its member portal on a VM in Azure. Members must reach it from the internet; the database behind it must not be reachable from the internet.",
  "steps": [
   {"situation": "Members get no response from the portal on HTTPS (port 443). The NSG has only the default rules.", "options": [
    {"text": "Add an inbound rule, for example priority 100, source Internet, port 443, Allow, to the web subnet's NSG.", "best": True, "feedback": "Inbound internet traffic is denied by the default rule 65500 until you allow it with a lower-numbered rule."},
    {"text": "Delete the DenyAllInbound default rule.", "best": False, "feedback": "Default rules can't be deleted; you override them with higher-priority rules."},
    {"text": "Give the database a public IP.", "best": False, "feedback": "That exposes the database and does not fix the portal."}]},
   {"situation": "Someone adds 'Allow Internet port 3389 (RDP) priority 200' so they can log in from home.", "options": [
    {"text": "Remove it; use a VPN or Azure Bastion instead of opening RDP to the whole internet.", "best": True, "feedback": "Remote desktop open to the internet is a classic attack target. Microsoft offers Azure Bastion for secure RDP/SSH without public exposure."},
    {"text": "Keep it but change the number to 4096.", "best": False, "feedback": "It would still be allowed, because it beats the default deny at 65500."},
    {"text": "Keep it; passwords are enough.", "best": False, "feedback": "Least privilege: don't open what you don't need."}]},
   {"situation": "The club's office needs a private, dependable connection to Azure that does not go over the internet.", "options": [
    {"text": "ExpressRoute.", "best": True, "feedback": "ExpressRoute is a dedicated private connection, not over the internet."},
    {"text": "VPN Gateway.", "best": False, "feedback": "VPN Gateway is encrypted, but it travels over the public internet."},
    {"text": "Azure DNS.", "best": False, "feedback": "DNS turns names into addresses; it isn't a connection."}]}]},
 "quiz": [
  {"q": "An NSG has rule 300 'Deny port 22' and rule 200 'Allow port 22' for the same source. What happens to SSH traffic?", "options": ["Denied, deny always wins", "Allowed, because 200 is checked first and matches", "Both rules are ignored", "It depends on the region"], "answer": 1, "why": "Lower number = higher priority; processing stops at the first match."},
  {"q": "Which connects your office to Azure over a dedicated private line that does not use the internet?", "options": ["VPN Gateway", "Virtual network peering", "Azure DNS", "ExpressRoute"], "answer": 3, "why": "ExpressRoute is a dedicated private connection."},
  {"q": "With only the default NSG rules, inbound traffic from the internet to a VM is...", "options": ["Denied by DenyAllInbound (65500)", "Allowed by AllowVNetInBound", "Allowed for port 443 only", "Allowed for 24 hours"], "answer": 0, "why": "Only VNet and load balancer traffic are allowed by default."},
  {"q": "VNet A is peered with B, and B with C. Can A reach C through B by default?", "options": ["Yes, peering is transitive", "Only with ExpressRoute", "No, peering is not transitive", "Only in the same subnet"], "answer": 2, "why": "Neither Azure VNets nor AWS VPCs allow transitive peering by default."}],
 "recap": {"points": ["VNet = your private network; subnets split it into slices.", "Azure subnets span all zones in a region (AWS subnets live in one AZ).", "NSG rules: 100-4096, lowest number first, first match wins; defaults allow VNet, deny internet.", "VPN Gateway = encrypted tunnel over the internet; ExpressRoute = private line.", "Peering joins VNets (not transitive); private endpoints keep services off the internet."],
  "terms": [["VNet", "virtual network"], ["NSG", "network security group: allow/deny rules"], ["Peering", "joining two VNets"], ["Load balancer", "spreads traffic over several servers"], ["Private endpoint", "a private IP for a platform service"]],
  "golf": "The VNet is the gated course, subnets are its holes, NSGs are the marshals, and ExpressRoute is the members-only road that never touches the public street."}}
