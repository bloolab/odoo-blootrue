import { registry } from "@web/core/registry";
import { _t } from "@web/core/l10n/translation";
import { BlooTrueWidget } from "@blootrue/interactions/blootrue_widget";

/**
 * Edit mode: no loader, no third-party script in the editor. A note in the
 * block says which widget it holds, so the block can be found and selected.
 * The note is removed again before the page is saved (blootrue_option_plugin).
 */
const BlooTrueWidgetEdit = (I) =>
    class extends I {
        start() {
            if (!this.mountEl) {
                return;
            }
            const note = document.createElement("div");
            note.className = "s_blootrue_placeholder";
            const label = this.el.dataset.btLabel;
            note.textContent = this.widget
                ? _t("BlooTrue widget: %(name)s. Save the page to see it live.", { name: label || this.widget.id })
                : _t("BlooTrue Reviews: pick one of your widgets in the panel on the right.");
            this.mountEl.replaceChildren(note);
        }
    };

registry.category("public.interactions.edit").add("blootrue.widget", {
    Interaction: BlooTrueWidget,
    mixin: BlooTrueWidgetEdit,
});
