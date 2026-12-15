---
title: Schedule
layout: home
nav_order: 1
---

# Foundations of Machine Learning
{: .fs-9 }

DS 3001 / DS 3021 · University of Virginia
{: .fs-6 .fw-300 }

[Get set up]({{ "/setup/" | relative_url }}){: .btn .btn-primary .mr-2 }
[View on GitHub](https://github.com/{{ site.repo }}){: .btn }

---

Each week has three sessions:

- **Monday:** math lecture (no computers)
- **Wednesday:** hands-on coding
- **Friday:** lab

Coding sessions link to the lecture slides and the notebook on GitHub, and labs link to their data and question sheet. Grey links haven't been posted yet. See [Setup]({{ "/setup/" | relative_url }}) to download the datasets first.

{% for unit in site.data.schedule %}
## {{ unit.unit }}

<table>
  <thead>
    <tr><th style="width:8rem">Date</th><th>Topic</th><th style="width:15rem">Materials</th></tr>
  </thead>
  <tbody>
  {%- for s in unit.sessions %}
    <tr>
      <td>{{ s.date }}</td>
      <td>
        {%- if s.type == "lab" or s.type == "project" -%}<span class="label label-uva">Lab</span> {{ s.topic }}
        {%- elsif s.type == "break" -%}<em>{{ s.topic }}</em>
        {%- else -%}{{ s.topic }}{%- endif -%}
      </td>
      <td>
        {%- for n in s.notes -%}{%- unless forloop.first %}<br>{% endunless -%}{%- if n.path contains "://" -%}<a href="{{ n.path }}">{{ n.label }}</a>{%- else -%}<a href="{{ n.path | relative_url }}">{{ n.label }}</a>{%- endif -%}{%- endfor -%}
        {%- if s.lecture -%}{%- if s.notes %}<br>{% endif -%}{% include lecture_links.html id=s.lecture %}{%- endif -%}
        {%- if s.lab -%}{%- if s.notes or s.lecture %}<br>{% endif -%}
          <a href="{{ 'labs/' | append: s.lab | append: '.html' | relative_url }}">Lab</a> ·
          <a href="https://github.com/{{ site.repo }}/blob/{{ site.branch }}/labs/{{ s.lab }}.qmd">Notebook</a>
        {%- endif -%}
        {%- for x in s.also -%}<br><a href="{{ 'lectures/' | append: x | append: '/' | append: x | append: '.slides.html' | relative_url }}">{{ x }} slides</a>{%- endfor -%}
        {%- if s.data and s.data != "" -%}
          {%- if s.lecture or s.notes or s.lab %} · {% endif -%}
          {%- if s.data contains "://" -%}<a href="{{ s.data }}">Data</a>
          {%- else -%}<a href="{{ s.data | relative_url }}">Data</a>{%- endif -%}
        {%- elsif s.data == "" -%}
          {%- if s.lecture or s.notes or s.lab %} · {% endif -%}<span class="tbd" title="Not posted yet">Data</span>
        {%- endif -%}
        {%- if s.pdf and s.pdf != "" -%}
          {%- if s.lecture or s.data or s.notes or s.lab %} · {% endif -%}<a href="{{ s.pdf | relative_url }}" download>Lab questions (PDF)</a>
        {%- elsif s.pdf == "" -%}
          {%- if s.lecture or s.data or s.notes or s.lab %} · {% endif -%}<span class="tbd" title="Not posted yet">Lab questions (PDF)</span>
        {%- endif -%}
      </td>
    </tr>
  {%- endfor %}
  {%- if unit.hw or unit.hw == "" %}
    <tr><td colspan="3">
      {%- if unit.hw and unit.hw != "" -%}<a href="{{ unit.hw | relative_url }}">Homework</a>
      {%- else -%}<span class="tbd" title="Not posted yet">Homework</span>{%- endif %} ·
      {% if unit.solutions and unit.solutions != "" -%}<a href="{{ unit.solutions | relative_url }}">Solutions</a>
      {%- else -%}<span class="tbd" title="Not posted yet">Solutions</span>{%- endif -%}
    </td></tr>
  {%- endif %}
  </tbody>
</table>
{% endfor %}
