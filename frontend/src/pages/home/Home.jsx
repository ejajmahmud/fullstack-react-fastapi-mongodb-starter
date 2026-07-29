import "./Home.css";

import axios from "axios";
import { useEffect, useState } from "react";

const Home = () => {
    const [message, setMessage] = useState("");
    const [status, setStatus] = useState("loading");
    const [time, setTime] = useState(new Date());

    useEffect(() => {
        const fetchHello = async () => {
            try {
                const response = await axios.get("api/");

                setMessage(response.data.message);
                setStatus("connected");
            } catch (e) {
                setMessage("Waiting");
                setStatus("offline");
            }
        };
        fetchHello();
    }, []);

    useEffect(() => {
        const interval = setInterval(() => setTime(new Date()), 1000);
        return () => clearInterval(interval);
    }, []);

    const formattedTime = time.toLocaleTimeString("en-US", {
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
        hour12: false,
    });

    return (
        <main className='hw-shell' data-testid='hello-world-page'>
            <div className='hw-grain' aria-hidden='true' />

            <header className='hw-top'>
                <div className='hw-brand' data-testid='brand-mark'>
                    <span className='hw-dot' />
                    <span className='hw-brand-text'>e1 / sandbox</span>
                </div>
                <div className='hw-meta' data-testid='status-meta'>
                    <span className={`hw-status hw-status-${status}`} data-testid='api-status'>
                        <span className='hw-status-pulse' />
                        {status === "connected"
                            ? "api online"
                            : status === "offline"
                              ? "api offline"
                              : "linking..."}
                    </span>
                    <span className='hw-clock' data-testid='clock'>
                        {formattedTime}
                    </span>
                </div>
            </header>

            <section className='hw-hero'>
                <p className='hw-eyebrow' data-testid='eyebrow'>
                    001 — first signal
                </p>
                <h1 className='hw-headline' data-testid='hello-headline'>
                    <span className='hw-line'>Hello,</span>
                    <span className='hw-line hw-line-accent'>
                        World
                        <span className='hw-cursor' aria-hidden='true' />
                    </span>
                </h1>
                <p className='hw-sub' data-testid='hello-subtext'>
                    A quiet handshake between a React client and a FastAPI service — rendered in
                    plain language, fetched in real time.
                </p>

                <div className='hw-payload' data-testid='api-payload'>
                    <div className='hw-payload-head'>
                        <span>GET</span>
                        <code>/api/</code>
                    </div>
                    <pre className='hw-payload-body' data-testid='api-response'>
                        {`{
  "message": "${message || "..."}"
}`}
                    </pre>
                </div>
            </section>

            <footer className='hw-bottom' data-testid='footer'>
                <span>made with intent</span>
                <span className='hw-divider' />
                <span>react · fastapi · mongo</span>
            </footer>
        </main>
    );
};

export default Home;
