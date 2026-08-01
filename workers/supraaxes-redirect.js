const SAUTX_ORIGIN = "https://sautx.com";

const destinations = new Map([
  ["/", "/"],
  ["/index.html", "/"],
  ["/technologies", "/technology/"],
  ["/technologies.html", "/technology/"],
  ["/service-workspace", "/secure-workspace/"],
  ["/service-workspace.html", "/secure-workspace/"],
  ["/service-access", "/products/#comparison"],
  ["/service-access.html", "/products/#comparison"],
  ["/service-protect", "/workflows/#restricted-systems"],
  ["/service-protect.html", "/workflows/#restricted-systems"],
  ["/about", "/company/#technical-continuity"],
  ["/about.html", "/company/#technical-continuity"],
  ["/TheSecondHalfofCloudComputing.pdf", "/insights/grant-the-task/"],
]);

export default {
  fetch(request) {
    const source = new URL(request.url);
    const destination = new URL(destinations.get(source.pathname) ?? "/", SAUTX_ORIGIN);
    destination.search = source.search;

    return Response.redirect(destination, 301);
  },
};
