// Letter body with salutation, paragraphs, and closing

// Salutation
{% if letter.salutation %}
{{ letter.salutation }},
{% elif letter.recipient_name %}
{{ locale.default_salutation }} {{ letter.recipient_name }},
{% else %}
{{ locale.to_whom_it_may_concern }},
{% endif %}

#v(1em)

// Opening paragraph
{{ letter.opening_paragraph }}

#v(1em)

// Body paragraphs
{% for paragraph in letter.body_paragraphs %}
{% if paragraph.title %}
// Titled paragraph
*{{ paragraph.title }}*

{% if paragraph.content %}
{{ paragraph.content }}
{% endif %}
{% if paragraph.bullets %}
{% for bullet in paragraph.bullets %}
- {{ bullet }}
{% endfor %}
{% endif %}
{% elif paragraph.text %}
// Simple text paragraph
{{ paragraph.text }}
{% elif paragraph.bullets %}
// Bulleted list
{% for bullet in paragraph.bullets %}
- {{ bullet }}
{% endfor %}
{% endif %}

#v(1em)
{% endfor %}

// Closing paragraph
{{ letter.closing_paragraph }}

#v(2em)

// Closing phrase
{% if letter.closing %}
{{ letter.closing }},
{% else %}
{{ locale.default_closing }},
{% endif %}

#v(3em)

// Signature
{% if letter.signature_image %}
#figure(
  image("{{ letter.signature_image }}", width: 5cm),
)
{% else %}
// Space for handwritten signature
#line(length: 5cm)
{% endif %}

#v(0.5em)

// Recommender name and title
{{ letter.recommender_name }}
{% if letter.recommender_title %}

{{ letter.recommender_title }}
{% endif %}
