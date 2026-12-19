import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { loadJS } from "@web/core/assets";
import { loaderUrl, mountClass, parseWidget } from "@blootrue/interactions/embed";

/**
 * The live site: the block's saved widget becomes the frozen mount
 * (<div class="blootrue-widget-{id}">) plus its loader, exactly what the
 * pasted snippet prints. Emptied again when the page goes into edit mode, so
 * nothing the loader renders is ever saved into the page.
 */
export class BlooTrueWidget extends Interaction {
    static selector = ".s_blootrue";

    setup() {
        this.mountEl = this.el.querySelector(".s_blootrue_mount");
        this.widget = parseWidget(this.el.dataset.btWidget);
    }

    start() {
        if (!this.mountEl || !this.widget) {
            return;
        }
        const div = document.createElement("div");
        div.className = mountClass(this.widget);
        this.mountEl.replaceChildren(div);
        loadJS(loaderUrl(this.widget)).catch(() => {});
    }

    destroy() {
        this.mountEl?.replaceChildren();
    }
}

registry.category("public.interactions").add("blootrue.widget", BlooTrueWidget);
