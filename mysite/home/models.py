from django.db import models
from wagtail.models import Page
from wagtail.images import get_image_model_string

from composer.panels import ComposerPanel


class HomePage(Page):
    composition_image = models.ForeignKey(
        get_image_model_string(),
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text="Image displayed behind the composition canvas.",
    )
    composition_rect_left = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Horizontal offset for the drawn rectangle in pixels.",
    )
    composition_rect_top = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Vertical offset for the drawn rectangle in pixels.",
    )
    composition_rect_width = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Width of the drawn rectangle in pixels.",
    )
    composition_rect_height = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Height of the drawn rectangle in pixels.",
    )

    content_panels = Page.content_panels + [
        ComposerPanel(),
    ]
