{% if letter.salutation %}{{ letter.salutation }},{% elif letter.recipient_name %}{{ locale.default_salutation }} {{ letter.recipient_name }},{% else %}{{ locale.to_whom_it_may_concern }},{% endif %}

{{ letter.opening_paragraph }}

{% for paragraph in letter.body_paragraphs %}
{% if paragraph.title %}
**{{ paragraph.title }}**

{% if paragraph.content %}{{ paragraph.content }}{% endif %}
{% if paragraph.bullets %}
{% for bullet in paragraph.bullets %}
- {{ bullet }}
{% endfor %}
{% endif %}
{% elif paragraph.text %}
{{ paragraph.text }}
{% elif paragraph.bullets %}
{% for bullet in paragraph.bullets %}
- {{ bullet }}
{% endfor %}
{% endif %}

{% endfor %}
{{ letter.closing_paragraph }}

{% if letter.closing %}{{ letter.closing }},{% else %}{{ locale.default_closing }},{% endif %}

---

{{ letter.recommender_name }}
{% if letter.recommender_title %}{{ letter.recommender_title }}{% endif %}
