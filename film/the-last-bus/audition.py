"""Optional offline auditions on Apple silicon. The renderer uses the selected FLACs."""

import argparse
from pathlib import Path

# Voice direction and the actual text for the original performances.
parts = {
    "sam": (
        "A real little boy, about six, speaking English with a natural gentle American accent. High young voice, very soft, tired, almost whispering so he doesn't wake his sister. First he asks hopefully. A long pause. In the last sentence his voice is small and cracks just a little as he tries to comfort his mother. Intimate film dialogue, quiet breaths. No music.",
        "Mom? ... Can I take my shoes off now? ... It's okay, Mom. ... I can sleep with them on.",
    ),
    "nad": (
        "Adult woman in her early thirties. English with a neutral American accent, slightly low and breathy, soft, very close mic, conversational. She's exhausted from holding her sleeping daughter and trying to keep her voice down. At first tender with her son, then pleading on the phone. Her voice trembles telling the story. Hurt, almost breaking, but she does not cry. Pauses to breathe between sentences. A private intimate scene in a serious film. No background sounds.",
        "Just a little longer, baby. ... Did you find us a room? ... When the river came through our kitchen, I told him we'd be back by dinner. ... That was five nights ago. ... Your message said you had three beds. ... In three different buildings, Maya. ... All of us? ... What if they're holding it for us? ... Maya, the last bus is here. ... Before I wake her up... are they expecting us?",
    ),
    "may": (
        "English with a clear neutral American accent. Woman in her late thirties with a warm, grounded, full low speaking voice. A tired caseworker on a quiet overnight phone shift. She sounds human, kind, and worried, trying to stay calm while she listens. Her voice falls with regret, briefly hopeful at finding a room, then hesitant. Authentic conversational rhythm with little hesitations, pauses between lines. Intimate dramatic film performance, dry close mic.",
        "Nadia? It's Maya. From Northstar. ... I'm still looking. ... I'm so sorry about yesterday. ... I know. ... I'm the one who sent it. ... Wait a second. ... Harbor House. One room. Sleeps three. ... The night desk says it's on hold. ... It doesn't say. ... She's still on the line. ... What can I tell her for sure?",
    ),
    "evan": (
        "An original adult male character in his late twenties. Quiet, expressive, lightly textured mid-low American voice with a natural conversational pace. He's a software engineer finishing a night shift. Quick, dry humor at first. Then he is suddenly fully awake and urgently asking someone over the phone. Shock gives way to determination. Natural hesitation and short breaths between different sentences. Intimate film dialogue recorded close, clean studio sound, no effects or music.",
        "Uh-oh. What'd we break? ... Nice. ... Hey, Maya. ... Hold on. Did you send that? ... Okay, send me the case. ... Mark! ... How many desks are on this version? ... I'll take it. ... Maya? I'm right here.",
    ),
    "mark": (
        "A middle-aged male manager in an overnight call center. Baritone. A little rough around the edges. Kind, lively and quick. A faint smile at first. He speaks casual American English, with a little east coast color. Then the smile disappears, he's worried, quieter, very serious. Conversational, natural and unforced. Dry close microphone. A movie performance with no background.",
        "Hey Evan. Know what your team's search engine did tonight? ... Nothing! Found a father and his girls a room in nine minutes. Used to take me two hours. ... All of them. ... Your team built it, Evan. Can you find out what happened? ... Can you fix it?",
    ),
    "driver": (
        "A middle aged man calling out to the passengers at a bus stop, in American English. He projects his voice above the rain from the door of a bus. Loud but kind, warm and direct. Clear studio sound. No background.",
        "Harbor House! Last bus tonight! ... Last call! ... Are you coming, ma'am?",
    ),
}

seeds = {"sam": 813, "nad": 59, "may": 77, "evan": 111, "mark": 541, "driver": 41}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role", choices=sorted(seeds))
    parser.add_argument("model", type=Path, help="Local Qwen3-TTS VoiceDesign model directory")
    parser.add_argument("--seed", type=int, help="Use a new seed to audition a different voice")
    parser.add_argument("--output", type=Path, help="New WAV file outside the selected takes")
    args = parser.parse_args()
    model_dir = args.model.expanduser().resolve()
    if not (model_dir / "config.json").is_file():
        parser.error("The model must already be on disk. Supply its local directory.")
    root = Path(__file__).resolve().parent
    seed = seeds[args.role] if args.seed is None else args.seed
    dest = (
        (args.output or root.parents[1] / ".local" / "film-cache" / f"audition-{args.role}-{seed}.wav")
        .expanduser()
        .resolve()
    )
    if dest.suffix.lower() != ".wav" or dest.exists() or dest.is_relative_to(root / "takes"):
        parser.error("Choose a new .wav path outside the selected takes directory.")
    dest.parent.mkdir(exist_ok=True, parents=True)

    import mlx.core as mx
    import numpy as np
    import soundfile as sf
    from mlx_audio.tts.utils import load_model

    model = load_model(model_dir)
    direction, words = parts[args.role]
    mx.random.seed(seed)
    output = list(
        model.generate_voice_design(
            text=words,
            instruct=direction,
            language="English",
            temperature=0.85,
            top_k=48,
            top_p=0.98,
            max_tokens=720,
        )
    )
    if not output:
        raise RuntimeError("No audio generated.")
    samples = np.concatenate([np.array(r.audio).flatten() for r in output])
    peak = np.max(np.abs(samples))
    if not 0 < peak < float("inf"):
        raise RuntimeError("Invalid waveform.")
    sf.write(dest, samples / peak * 0.9, output[0].sample_rate)
    print(f"{dest} ({len(samples) / output[0].sample_rate:.2f} seconds)")


if __name__ == "__main__":
    main()
