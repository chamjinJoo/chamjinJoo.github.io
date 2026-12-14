---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

## Education

- M.S. student, Kim Jaechul Graduate School of AI, KAIST

## Research interests

- Reinforcement learning
- Multi-agent reinforcement learning
- Causal inference

## Publications

{% for post in site.publications reversed %}
- [{{ post.title }}]({{ post.url | relative_url }}){% if post.venue %}, {{ post.venue }}{% endif %}
{% endfor %}
