# {{ letter.recommender_name }}

{% if letter.recommender_title %}{{ letter.recommender_title }}
{% endif %}{% if letter.recommender_organization %}{{ letter.recommender_organization }}
{% endif %}{% if letter.recommender_address %}{{ letter.recommender_address }}
{% endif %}{% if letter.recommender_email %}{{ letter.recommender_email }}{% endif %}{% if letter.recommender_email and letter.recommender_phone %} | {% endif %}{% if letter.recommender_phone %}{{ letter.recommender_phone|remove_tel_prefix }}{% endif %}

---

{% if letter.date %}{{ letter.date.strftime("%B %d, %Y") }}{% else %}{{ settings.current_date.strftime("%B %d, %Y") if settings.current_date else "" }}{% endif %}

{% if letter.recipient_name %}
{{ letter.recipient_name }}
{% if letter.recipient_title %}{{ letter.recipient_title }}
{% endif %}{% if letter.recipient_organization %}{{ letter.recipient_organization }}
{% endif %}{% if letter.recipient_address %}{{ letter.recipient_address }}
{% endif %}
{% endif %}
{% if letter.subject %}
**{{ locale.subject_prefix }}** {{ letter.subject }}

{% endif %}
