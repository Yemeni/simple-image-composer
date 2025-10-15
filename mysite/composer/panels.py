from collections import OrderedDict

from wagtail.admin.panels import Panel


class ComposerPanel(Panel):
    template_name = "wagtailadmin/image_composer_panel.html"
    field_names = (
        "composition_image",
        "composition_rect_left",
        "composition_rect_top",
        "composition_rect_width",
        "composition_rect_height",
    )

    def get_form_options(self):
        return {"fields": list(self.field_names)}

    def clone(self):  # pragma: no cover - simple passthrough
        return self.__class__()

    class BoundPanel(Panel.BoundPanel):
        template_name = "wagtailadmin/image_composer_panel.html"

        def get_context_data(self, parent_context):
            context = super().get_context_data(parent_context)
            instance = parent_context.get("instance")
            form = self.form

            context["instance"] = instance
            context["image_field"] = form["composition_image"]
            context["image_field_name"] = form["composition_image"].html_name
            rect_fields = OrderedDict(
                (
                    ("left", form["composition_rect_left"]),
                    ("top", form["composition_rect_top"]),
                    ("width", form["composition_rect_width"]),
                    ("height", form["composition_rect_height"]),
                )
            )
            context["rect_fields"] = rect_fields
            context["rect_field_errors"] = [
                (name, field.errors) for name, field in rect_fields.items() if field.errors
            ]

            initial_image = None
            if instance and getattr(instance, "composition_image", None):
                image = instance.composition_image
                image_url = getattr(getattr(image, "file", None), "url", "")
                if image_url:
                    initial_image = {
                        "id": image.pk,
                        "url": image_url,
                        "width": getattr(image, "width", None),
                        "height": getattr(image, "height", None),
                    }

            context["initial_image"] = initial_image

            rect_values = None
            if instance:
                rect_data = {
                    "left": instance.composition_rect_left,
                    "top": instance.composition_rect_top,
                    "width": instance.composition_rect_width,
                    "height": instance.composition_rect_height,
                }
                if all(value is not None for value in rect_data.values()):
                    rect_values = rect_data

            context["initial_rect"] = rect_values
            context["script_prefix"] = f"{self.prefix}-composer"
            return context


# Backwards compatibility for earlier imports
ImageComposerPanel = ComposerPanel
