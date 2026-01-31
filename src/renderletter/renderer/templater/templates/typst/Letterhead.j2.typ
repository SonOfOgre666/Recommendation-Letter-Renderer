// Letterhead section with recommender and recipient information
{% if letter.letterhead_image %}
// Display letterhead image
#figure(
  image("{{ letter.letterhead_image }}", width: 100%),
)
#v(1em)
{% endif %}

// Recommender information
#text(weight: "bold", size: 12pt)[{{ letter.recommender_name }}]
#v(0.3em)

{% if letter.recommender_title %}
{{ letter.recommender_title }}
#v(0.2em)
{% endif %}

{% if letter.recommender_organization %}
{{ letter.recommender_organization }}
#v(0.2em)
{% endif %}

{% if letter.recommender_address %}
{{ letter.recommender_address }}
#v(0.2em)
{% endif %}

{% if letter.recommender_email or letter.recommender_phone %}
// Contact information
{% if letter.recommender_email %}#link("mailto:{{ letter.recommender_email }}")[`{{ letter.recommender_email }}`]{% endif %}{% if letter.recommender_email and letter.recommender_phone %} | {% endif %}{% if letter.recommender_phone %}{{ letter.recommender_phone|remove_tel_prefix }}{% endif %}

#v(0.5em)
{% endif %}

#v(2em)

// Date
{% if letter.date %}
{{ letter.date.strftime("%B %d, %Y") }}
{% else %}
{{ settings.current_date.strftime("%B %d, %Y") if settings.current_date else "" }}
{% endif %}

#v(2em)

// Recipient address
{% if letter.recipient_name %}
{{ letter.recipient_name }}
#v(0.2em)
{% if letter.recipient_title %}
{{ letter.recipient_title }}
#v(0.2em)
{% endif %}
{% if letter.recipient_organization %}
{{ letter.recipient_organization }}
#v(0.2em)
{% endif %}
{% if letter.recipient_address %}
{{ letter.recipient_address }}
#v(0.2em)
{% endif %}
#v(1em)
{% endif %}

// Subject line
{% if letter.subject %}
*{{ locale.subject_prefix }}* {{ letter.subject }}
#v(1em)
{% endif %}
