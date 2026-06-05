document.addEventListener("DOMContentLoaded", () => {
    const header = document.querySelector("#site-header");
    const menuButton = document.querySelector(".menu-toggle");
    const navPanel = document.querySelector(".nav-panel");
    const revealItems = document.querySelectorAll(".reveal");
    const counters = document.querySelectorAll("[data-count]");

    const updateHeader = () => {
        header?.classList.toggle("scrolled", window.scrollY > 8);
    };

    updateHeader();
    window.addEventListener("scroll", updateHeader, { passive: true });

    menuButton?.addEventListener("click", () => {
        const isOpen = navPanel.classList.toggle("open");
        menuButton.setAttribute("aria-expanded", String(isOpen));
    });

    navPanel?.querySelectorAll("a").forEach((link) => {
        link.addEventListener("click", () => {
            navPanel.classList.remove("open");
            menuButton?.setAttribute("aria-expanded", "false");
        });
    });

    const revealObserver = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("visible");
                    revealObserver.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.12 }
    );

    revealItems.forEach((item) => revealObserver.observe(item));

    const animateCounter = (counter) => {
        const target = Number(counter.dataset.count);
        const suffix = counter.dataset.suffix || "";
        const duration = 900;
        const start = performance.now();

        const tick = (now) => {
            const progress = Math.min((now - start) / duration, 1);
            counter.textContent = `${Math.floor(progress * target).toLocaleString()}${suffix}`;
            if (progress < 1) requestAnimationFrame(tick);
        };

        requestAnimationFrame(tick);
    };

    const counterObserver = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                    counterObserver.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.5 }
    );

    counters.forEach((counter) => counterObserver.observe(counter));

    document.querySelectorAll(".password-toggle").forEach((button) => {
        button.addEventListener("click", () => {
            const input = button.previousElementSibling;
            const showing = input.type === "text";
            input.type = showing ? "password" : "text";
            button.textContent = showing ? "Show" : "Hide";
            button.setAttribute("aria-label", showing ? "Show password" : "Hide password");
        });
    });

    document.querySelectorAll(".app-message button").forEach((button) => {
        button.addEventListener("click", () => button.parentElement.remove());
    });

    const steps = [...document.querySelectorAll(".wizard-step")];
    if (steps.length) {
        let currentStep = 0;
        const previous = document.querySelector(".wizard-prev");
        const next = document.querySelector(".wizard-next");
        const submit = document.querySelector(".wizard-submit");
        const label = document.querySelector("#step-label");
        const progress = document.querySelector("#wizard-progress");
        const renderStep = () => {
            steps.forEach((step, index) => step.classList.toggle("active", index === currentStep));
            previous.style.visibility = currentStep ? "visible" : "hidden";
            next.style.display = currentStep === steps.length - 1 ? "none" : "inline-flex";
            submit.style.display = currentStep === steps.length - 1 ? "inline-flex" : "none";
            label.textContent = `Step ${currentStep + 1} of ${steps.length}`;
            progress.style.width = `${((currentStep + 1) / steps.length) * 100}%`;
        };
        next.addEventListener("click", () => {
            const fields = [...steps[currentStep].querySelectorAll("input, select")];
            if (fields.every((field) => field.reportValidity())) {
                currentStep += 1;
                renderStep();
            }
        });
        previous.addEventListener("click", () => {
            currentStep -= 1;
            renderStep();
        });
        renderStep();
    }

    document.querySelectorAll(".slider-field input").forEach((slider) => {
        const output = slider.closest(".slider-field").querySelector("b");
        const update = () => output.textContent = slider.value;
        slider.addEventListener("input", update);
        update();
    });

    const chatForm = document.querySelector("#chat-form");
    document.querySelectorAll(".prompt-list button").forEach((button) => {
        button.addEventListener("click", () => {
            const input = document.querySelector("#chat-input");
            input.value = button.textContent;
            input.focus();
        });
    });
    chatForm?.addEventListener("submit", async (event) => {
        event.preventDefault();
        const input = document.querySelector("#chat-input");
        const container = document.querySelector("#chat-messages");
        const question = input.value.trim();
        if (!question) return;
        container.insertAdjacentHTML("beforeend", `<div class="chat-message user"><p>${escapeHtml(question)}</p></div>`);
        input.value = "";
        const body = new FormData(chatForm);
        body.set("message", question);
        const response = await fetch(chatForm.action || window.location.href, { method: "POST", body });
        const data = await response.json();
        container.insertAdjacentHTML("beforeend", `<div class="chat-message bot"><span>&#10022;</span><p>${escapeHtml(data.response || data.error)}</p></div>`);
        container.scrollTop = container.scrollHeight;
    });
});

const escapeHtml = (text) => {
    const node = document.createElement("div");
    node.textContent = text;
    return node.innerHTML;
};
