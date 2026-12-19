/**
 * The frozen public embed, the same one the pasted snippet, the WordPress
 * plugin and the other CMS modules print. This file only USES the addresses;
 * it never moves one.
 *
 *   reviews      <div class="blootrue-widget-{id}">      + /api/widgets/platform.js (once per page)
 *   showcase     <div class="blootrue-showcase-{id}">    + /api/showcase/embed/{id}/loader.js
 *   photo-quote  <div class="blootrue-photo-quote-{id}"> + /api/photo-quote/embed/{id}/loader.js
 *   video-reviews <div class="blootrue-video-reviews-{id}"> + /api/video-reviews/embed/{id}/loader.js
 *
 * Only an id matching [A-Za-z0-9_-]{6,40} ever reaches the page.
 */
export const API = "https://api.blootrue.com";
const ID = "([A-Za-z0-9_-]{6,40})";
const MOUNT_RE = new RegExp("blootrue-(widget|showcase|photo-quote|video-reviews)-" + ID);
const LOADER_RE = new RegExp("/api/(showcase|photo-quote|video-reviews)/embed/" + ID + "/");
const WIDGET_RE = new RegExp("/api/widgets/embed/" + ID + "/");
const BARE_RE = new RegExp("^" + ID + "$");

/** A widget id or a whole embed code -> {type, id}, or null. */
export function parseWidget(input) {
    const v = String(input || "").trim();
    if (!v) {
        return null;
    }
    let m = v.match(MOUNT_RE);
    if (m) {
        return { type: m[1], id: m[2] };
    }
    m = v.match(LOADER_RE);
    if (m) {
        return { type: m[1], id: m[2] };
    }
    m = v.match(WIDGET_RE);
    if (m) {
        return { type: "widget", id: m[1] };
    }
    m = v.match(BARE_RE);
    if (m) {
        return { type: "widget", id: m[1] };
    }
    return null;
}

/** The mount class: what the page stores and what the loader looks for. */
export function mountClass(w) {
    return "blootrue-" + w.type + "-" + w.id;
}

/** platform.js for reviews (shared by every widget on the page), a per-id loader otherwise. */
export function loaderUrl(w) {
    if (w.type === "widget") {
        return API + "/api/widgets/platform.js";
    }
    return API + "/api/" + w.type + "/embed/" + encodeURIComponent(w.id) + "/loader.js";
}
