// Letter document configuration
#set page(
  paper: "{{ design.page.size }}",
  margin: (
    top: {{ design.page.top_margin }},
    bottom: {{ design.page.bottom_margin }},
    left: {{ design.page.left_margin }},
    right: {{ design.page.right_margin }},
  ),
)

// Typography settings
#set text(
  font: "{{ design.typography.font_family.body }}",
  size: {{ design.typography.font_size.body }},
  fill: {{ design.colors.body.as_rgb() }},
)

#set par(
  justify: {% if design.typography.alignment == "justify" %}true{% else %}false{% endif %},
  leading: {{ design.typography.line_spacing }},
)

// Link settings
#show link: set text(fill: {{ design.colors.links.as_rgb() }})
{% if design.links.underline %}
#show link: underline
{% endif %}
