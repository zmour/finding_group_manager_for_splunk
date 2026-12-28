# Finding Group Manager for Splunk

**Download:** [finding_group_manager_for_splunk-1.1.0.tgz](https://github.com/zmour/finding_group_manager_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

In ES 8, closing a finding group or an investigation does not always close the findings inside it, intermediate findings stay hidden, and the original findings of a group stay in the queue. This app maps each group to its included findings, propagates status, owner, disposition and urgency to them (`| fgprop`, dry run first), lists the intermediate findings (risk events) behind each group with a bulk false-positive verdict, and keeps a lookup of grouped findings so queues can hide them with `` `fgm_hide_grouped` ``.

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.

Requires **Splunk Enterprise Security** 7.x or 8.x (Splunk Cloud or Enterprise). ES 8 investigations are read and updated through the ES public REST API v2 (`missioncontrol/public/v2`); ES 7 notables through `notable_update`.

## Pages
- **Overview**: flow map groups → risk objects → detections
- **Propagate**: group → findings, dry run
- **Intermediate**: risk events behind groups, bulk false positive
- **Hidden**: grouped originals and the hide macro

## How to use it
1. The mapping search runs every 10 minutes and is read-only (it only writes the app's own collection).
2. On *Propagate*, choose a group or `*`, read the plan, switch dry run off to apply.
3. On *Intermediate*, filter by object and detection, give a reason, switch dry run off to mark them false positive.
4. Add `` `fgm_hide_grouped` `` to your queues to hide findings already in a group.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D flow map panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## License

Apache-2.0. Bundled libraries keep their own license.
